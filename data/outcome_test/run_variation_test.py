"""
Run the variation test: 4 questions x 3 files x 6 language models x 5 rounds, through OpenRouter.

Every request is a new conversation, with the same wording and each model's default
settings. Requests are in random order within each round, so that if the spending limit
is reached, the finished rounds still cover every question, file and model equally.
Every reply is saved as it arrives, failures included. If the program stops, start it
again: finished requests are not repeated.

Usage, from the repository's folder:
    python data/outcome_test/run_variation_test.py --trial     # 1 cheap request
    python data/outcome_test/run_variation_test.py             # the test

The OpenRouter key is typed when asked for. It is not shown, saved or written to a file.
"""
import argparse
import ctypes
import getpass
import hashlib
import json
import random
import sys
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

FOLDER = Path(__file__).resolve().parent / "round-3"
PLAN = FOLDER / "plan.json"
HASHES = FOLDER / "frozen.json"
REPLIES = FOLDER / "replies.jsonl"
TRIAL = FOLDER / "trial.jsonl"
ADDRESS = "https://openrouter.ai/api/v1"
ATTEMPTS = 3
REQUESTS_AT_ONCE = 6


def load_plan():
    return json.loads(PLAN.read_text(encoding="utf-8"))


def sha256(path):
    """Line endings are made the same first, because Git can change them on Windows."""
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def check_frozen():
    for name, expected in json.loads(HASHES.read_text(encoding="utf-8")).items():
        if sha256((FOLDER / name).resolve()) != expected:
            sys.exit(f"Stopped: {name} is not the frozen version.")


def requests_in_order(plan):
    """Every request, in a random order within each round that is the same each time."""
    order = random.Random(plan["random_seed"])
    result = []
    for number in range(1, plan["rounds"] + 1):
        one_round = [{"round": number, "question": q["id"], "file": f, "model": m}
                     for q in plan["questions"] for f in plan["files"] for m in plan["models"]]
        order.shuffle(one_round)
        result += one_round
    return result


def key_of(record):
    return (record["round"], record["question"], record["file"], record["model"])


def prompt_for(plan, question_id, file_text):
    """The file first and the question last, so that a provider can reuse its reading of the file."""
    question = next(q for q in plan["questions"] if q["id"] == question_id)
    return [f"<file>\n{file_text}\n</file>",
            f"{plan['instruction']}\n\nQuestion: {question['question']}\n\n"
            f"End your reply with one line in this form: {question['last_line']}"]


def call(api_key, model, parts, longest):
    """One new conversation. No web access and no settings other than the longest reply."""
    content = [{"type": "text", "text": part} for part in parts]
    if model.startswith("anthropic/") and len(content) > 1:
        content[0]["cache_control"] = {"type": "ephemeral"}
    body = {"model": model, "messages": [{"role": "user", "content": content}],
            "max_tokens": longest, "usage": {"include": True}}
    request = urllib.request.Request(
        f"{ADDRESS}/chat/completions", data=json.dumps(body).encode("utf-8"),
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=900) as reply:
        return json.loads(reply.read().decode("utf-8"))


def read_reply(answer):
    if "choices" not in answer or not answer["choices"]:
        raise ValueError(json.dumps(answer.get("error", answer))[:300])
    choice, usage = answer["choices"][0], answer.get("usage") or {}
    return {"reply": (choice.get("message") or {}).get("content") or "",
            "finish_reason": choice.get("finish_reason"), "model_used": answer.get("model"),
            "provider": answer.get("provider"), "cost": usage.get("cost") or 0,
            "tokens_in": usage.get("prompt_tokens"), "tokens_out": usage.get("completion_tokens")}


def ask(api_key, model, parts, longest, caller=call, wait=time.sleep):
    """Up to 3 attempts after a technical failure only; a reply is never asked for again."""
    error = ""
    for attempt in range(1, ATTEMPTS + 1):
        try:
            return {**read_reply(caller(api_key, model, parts, longest)), "attempts": attempt}
        except urllib.error.HTTPError as problem:
            error = f"HTTP {problem.code}: {problem.read().decode('utf-8', 'replace')[:300]}"
            if problem.code in (401, 402, 403, 404):
                break
        except (OSError, ValueError) as problem:
            error = f"{type(problem).__name__}: {problem}"
        if attempt < ATTEMPTS:
            wait(10 * attempt)
    return {"reply": "", "error": error, "cost": 0, "attempts": attempt}


def load_replies(path=REPLIES):
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]


def check_models(plan):
    """Stop before any paid request if a model's name is not on OpenRouter's list."""
    with urllib.request.urlopen(f"{ADDRESS}/models", timeout=60) as reply:
        listed = {model["id"] for model in json.loads(reply.read().decode("utf-8"))["data"]}
    missing = [m for m in plan["models"] + [plan["model_for_the_trial"]] if m not in listed]
    if missing:
        sys.exit("Stopped: not on OpenRouter's list: " + ", ".join(missing))


def keep_windows_awake(on):
    if sys.platform == "win32":
        ctypes.windll.kernel32.SetThreadExecutionState(0x80000001 if on else 0x80000000)


def run(plan, api_key, path=REPLIES, caller=call, wait=time.sleep):
    texts = {f: (FOLDER / name).resolve().read_text(encoding="utf-8")
             for f, name in plan["files"].items()}
    saved = load_replies(path)
    done = {key_of(r) for r in saved if not r.get("error")}
    spent = sum(r["cost"] for r in saved)
    lock, total = threading.Lock(), len(requests_in_order(plan))
    refused = []

    def one(item):
        nonlocal spent
        with lock:
            if spent >= plan["spending_limit_dollars"] or refused:
                return
        started = datetime.now(timezone.utc).isoformat(timespec="seconds")
        parts = prompt_for(plan, item["question"], texts[item["file"]])
        record = {**item, "started": started,
                  **ask(api_key, item["model"], parts, plan["longest_reply_tokens"], caller, wait)}
        with lock:
            with path.open("a", encoding="utf-8", newline="\n") as out:
                out.write(json.dumps(record, ensure_ascii=False) + "\n")
            spent += record["cost"]
            if record.get("error", "").startswith(("HTTP 401", "HTTP 402")):
                refused.append(record["error"])
            if not record.get("error"):
                done.add(key_of(item))
            print(f"{len(done)} of {total} | ${spent:.2f} | round {item['round']} {item['question']} "
                  f"file {item['file']} {item['model']} {record.get('error', '')}", flush=True)

    for number in range(1, plan["rounds"] + 1):
        waiting = [i for i in requests_in_order(plan)
                   if i["round"] == number and key_of(i) not in done]
        with ThreadPoolExecutor(REQUESTS_AT_ONCE) as pool:
            list(pool.map(one, waiting))
    if refused:
        print("Stopped: the key or the credit was refused.", refused[0])
    print(f"Finished: {len(done)} of {total} replies, ${spent:.2f} spent.")
    return done, spent


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--trial", action="store_true")
    trial = parser.parse_args().trial
    plan = load_plan()
    check_frozen()
    check_models(plan)
    api_key = getpass.getpass("Paste your OpenRouter key here (it will not be shown), then press Enter: ").strip()
    if trial:
        text = (FOLDER / plan["files"]["B"]).read_text(encoding="utf-8")
        record = ask(api_key, plan["model_for_the_trial"],
                     [f"<file>\n{text}\n</file>", plan["question_for_the_trial"]], 4000)
        with TRIAL.open("a", encoding="utf-8", newline="\n") as out:
            out.write(json.dumps(record, ensure_ascii=False) + "\n")
        if record.get("error"):
            sys.exit("The trial failed: " + record["error"])
        print(record["reply"][-300:])
        print(f"The trial worked. Cost ${record['cost']:.4f}; file B is {record['tokens_in']:,} tokens.")
        return
    keep_windows_awake(True)
    try:
        run(plan, api_key)
    finally:
        keep_windows_awake(False)


if __name__ == "__main__":
    main()
