"""
Repeat the replies of the variation test that were cut off by the limit on their length.

In the first run, 43 of 360 replies reached the limit of 24,000 tokens (or ended in an
error) before an answer was given, most of them with file B. Only those requests are
repeated, with the same wording and a limit of 80,000 tokens. Everything else is unchanged.
A request that is cut off again is not asked a third time; one that
ends in a technical failure is. Requests go in the order of the
rounds, so that if the credit runs out, the earlier rounds are complete.

Usage, from the repository's folder, with the OpenRouter key copied to the clipboard (Windows):
    python data/outcome_test/repeat_cut_off_replies.py --check   # free: no request to a language model
    python data/outcome_test/repeat_cut_off_replies.py           # the repeat
"""
import json
import shutil
import subprocess
import sys
import threading
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_variation_test as first  # noqa: E402

FIRST_RUN = first.FOLDER / "replies-first-run.jsonl"
REPEATED = first.FOLDER / "replies-repeated.jsonl"
LONGEST_REPLY_TOKENS = 80000
REQUESTS_AT_ONCE = 1  # OpenRouter sets credit aside for every request under way


def cut_off(record):
    return record.get("finish_reason") != "stop" or not record["reply"].strip()


def failed(record):
    """A technical failure: no reply came, so the request can be sent again."""
    return bool(record.get("error")) or record.get("finish_reason") == "error"


def to_repeat(records):
    return sorted((r for r in records if cut_off(r)), key=first.key_of)


def combined(records, repeated):
    """The first run with each cut-off reply replaced by its repeat, where there is one."""
    again = {first.key_of(r): r for r in repeated if not failed(r)}
    return [again.get(first.key_of(r), r) if cut_off(r) else r for r in records]


def key_from_clipboard():
    copied = subprocess.run(["powershell", "-NoProfile", "-Command", "Get-Clipboard"],
                            capture_output=True, text=True).stdout.strip()
    if not copied.startswith("sk-or-"):
        sys.exit("The key is not on the clipboard: copy it, then run this again.")
    return copied


def key_details(api_key):
    """What OpenRouter says about the key. This request is free."""
    request = urllib.request.Request(f"{first.ADDRESS}/key", headers={"Authorization": f"Bearer {api_key}"})
    with urllib.request.urlopen(request, timeout=60) as reply:
        return json.loads(reply.read().decode("utf-8"))["data"]


def check(api_key, records, path=REPEATED, details=key_details):
    """Check the key and the saved replies, and copy the saved replies, without spending anything."""
    try:
        key = details(api_key)
    except urllib.error.HTTPError as problem:
        sys.exit(f"NOT READY: OpenRouter refused the key (HTTP {problem.code}). Create a new key and copy it.")
    left = key.get("limit_remaining")
    saved = {first.key_of(r) for r in first.load_replies(path) if not failed(r)}
    if path.exists():
        shutil.copyfile(path, path.with_name(path.stem + "-copy.jsonl"))
    print("The key works. Its limit: " + ("none" if left is None else f"${left:.2f} left") + ".")
    print(f"Saved so far: {len(saved)} of {len(to_repeat(records))}. Nothing was spent.")
    if left is not None and left < 15:
        sys.exit("NOT READY: the key's limit is too low. Create a key with a credit limit of 20.")
    print("READY, if your OpenRouter balance is at least $10.")


def run(plan, api_key, records, path=REPEATED, caller=first.call):
    texts = {f: (first.FOLDER / name).resolve().read_text(encoding="utf-8")
             for f, name in plan["files"].items()}
    saved = first.load_replies(path)
    done = {first.key_of(r) for r in saved if not failed(r)}
    everything = to_repeat(records)
    spent, refused, lock = sum(r["cost"] for r in saved), [], threading.Lock()

    def one(old):
        nonlocal spent
        if refused:
            return
        item = {name: old[name] for name in ("round", "question", "file", "model")}
        started = datetime.now(timezone.utc).isoformat(timespec="seconds")
        parts = first.prompt_for(plan, item["question"], texts[item["file"]])
        record = {**item, "started": started, "repeated": True,
                  **first.ask(api_key, item["model"], parts, LONGEST_REPLY_TOKENS, caller)}
        with lock:
            with path.open("a", encoding="utf-8", newline="\n") as out:
                out.write(json.dumps(record, ensure_ascii=False) + "\n")
            spent += record["cost"]
            if record.get("error", "").startswith(("HTTP 401", "HTTP 402")):
                refused.append(record["error"])
            if not failed(record):
                done.add(first.key_of(item))
            note = record.get("error") or ("failed, not charged: will be sent again next time" if failed(record)
                                              else "cut off again" if cut_off(record) else "")
            print(f"{len(done)} of {len(everything)} | ${spent:.2f} | round {item['round']} "
                  f"{item['question']} file {item['file']} {item['model']} {note}", flush=True)

    with ThreadPoolExecutor(REQUESTS_AT_ONCE) as pool:
        list(pool.map(one, [r for r in everything if first.key_of(r) not in done]))
    if refused:
        print("Stopped: the key or the credit was refused.", refused[0])
    print(f"Finished: {len(done)} of {len(everything)} repeated, ${spent:.2f} spent.")


def main():
    plan = first.load_plan()
    first.check_frozen()
    api_key = key_from_clipboard()
    if "--check" in sys.argv[1:]:
        check(api_key, first.load_replies(FIRST_RUN))
        return
    first.keep_windows_awake(True)
    try:
        run(plan, api_key, first.load_replies(FIRST_RUN))
    finally:
        first.keep_windows_awake(False)


if __name__ == "__main__":
    main()
