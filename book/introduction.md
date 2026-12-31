# Introduction — What do data businesses need to do differently?

The question that clients ask me most often about data products, by far, is "Where does this data come from?"

What they are really asking is whether they can trust it because they know how painful it is when trust is lost. Imagine a finance director who uploads an Excel file that someone gave them from the finance (ERP) system, maybe types in a few parameters and then asks an AI tool: "How much cash will the new plant bring in over its first three years, and which plan is that based on?" A language model will answer in seconds, and the answer may even be correct. It certainly will sound correct. But if somebody else does the same in another AI chat, with different data and different names, they will get a different answer that is also correct. Then there are painful meetings to agree on two versions of correct.

Investors ask a different question about businesses with proprietary data at their core. They usually ask it in terms of moats and scale. As I understand it, what they want to know is this: is there a moat that is not just a bottleneck?

For data to be a moat, figures should come from an internal calculation model, even if that is as simple as transforming a raw input. The choices of inputs into that model are defended by expertise that is hard to reproduce. When a business says that its data are proprietary, this is often what it means: the choices behind the figures are its own and no one else can easily solve that problem. But however much you might trust the expert to know their stuff, if every time you have a problem you have to go back to the same expert, the expert becomes a bottleneck, and the business will fail to scale. The extent to which data that lives in someone's head counts as proprietary is now an open question.

Many hope that AI will magically solve these problems. If AI cannot help us get a useful answer to an important question more quickly and cheaply, what value does it add?

The solution that is fully explained in this book, the Governed RAG, is a way to manage these problems. It puts AI in its place and human experts in theirs. (RAG is retrieval-augmented generation: a search finds passages, and a language model uses them to answer.) The figures come from the calculation model. The language model is used only to explain them, and every figure is shown with where it comes from. It is not perfect, nothing is when humans interact, but it is a substantial improvement on plain RAG.

There are four reasons, and together they lead to a better commercial outcome.

## 1. The figures are calculated

The user asks a question which needs a figure to answer it. In plain RAG, the whole answer is written by the language model, figures included. In one test I carried out, six language models were given the same data and asked how much of Japan's growth in real net national income (NNI, a measure of what residents earn) per head was due to growth in real GDP per head. A third of the 30 answers had no figure, and the others ran from 14% to 151%. When the models were also given written rules, 29 of the 30 answers were about 223%. Only one was different, because the language model interpreted the question differently. In the Governed RAG, the rules are in code and the user is shown how the question was read. If it is read correctly, the figure is the same each time. That does not make it the only correct figure. It is the figure that follows from a rule the business has agreed, and the rule can be read and changed.

## 2. Errors can be managed

Everyday language is ambiguous, and part of the joy of business conversation is working out what is meant and why it matters. The large and wonderful world of statistics has many ways to turn a problem into an answer based on evidence. No one can write rules that link every question uncontroversially to a figure and the probabilistic approach of language models has some value. Yet, some questions will be misread, and some wrong explanations will pass the checks.

If we acknowledge this, we can manage this better. In the Governed RAG, a user sees how the question was read, and can correct it. There is also a trade-off between giving a wrong answer and giving no answer when a correct one was possible. A product team can decide where to set it in the Governed RAG, and be accountable for that decision.

## 3. The quality of the data is explained

Data quality is often discussed as an ideal, like other values that people care about deeply. Isaiah Berlin described the ideal as: "all genuine questions must have one true answer and one only, all the rest being necessarily errors", and "there must be a dependable path toward the discovery of these truths" (Berlin, 1988). He added a third part: that all the true answers must fit together. He argued against this ideal. In data, too, the world's most well-known secret is that useful data are not perfect, and that they are imperfect in many different and interesting ways. Everyone who works with data knows it, but few are brave enough to admit it.

The truth is that there is no dependable single path on which data can be measured or traverse from bad to good. Data quality has many dimensions, and there are "collisions" between them, as Berlin said (of values). So we have to make trade-offs.

An early estimate of GDP is timely, but it will be revised. A later one is more accurate, but it may come after the decision. The same series can also suit one purpose and not another: hours worked may be good enough to compare two years, but not two countries.

In the Governed RAG, every figure is shown with a data quality rating for its purpose, based on a published framework, with the dimension and the reason behind it. An expert can explain how the data were measured, and build trust by doing so. But this works only if it is written down, so that others can explain it too, and that now really matters.

## 4. The expert's knowledge is written down

In many data businesses, an expert produces the figures, knows their data quality and answers the questions about them. Too little of this is documented. This has always been a gripe. But now that it holds back AI enablement, and the revenue from it, it is more than a gripe.

For a Governed RAG, each definition, formula and rating has to be written down before a question can be answered. This changes who does what. I find it useful to separate two roles. The vertical domain expert, a specialist in one subject, knows how the data were made, so they write the definitions and explain the quality of the data. The horizontal domain expert, who works across subjects, checks these against common rules and writes the formulas, and both agree them. But neither can decide alone what is good enough. That depends on what the figures are used for, so users and the product team should be asked. In a small business, one person may do both jobs, as I did for this book. What matters is that each judgement is written down, with a name and a reason, so that others can question it. Chapter 16 shows how this is done, with an ontology pipeline. Then the work can grow without taking more of the expert's time than is necessary.

In an example I tested, adding Japan to the data took no new expert judgements. Adding India took 11, because its data quality is more complex. So the cost of growth can be discussed before the money is spent.

## The calculation model is deliberately apart from the RAG

In the Governed RAG, calculations and query are in different but interoperable systems. The example in this book is a model of real NNI per head, called the NNI model from here on. A question in RAG can read its figures or consult its metadata, but it cannot change them.

A user's own scenario is a different task, so it takes a different route. In a full-scale production version, a what-if question would open a separate window, where the user chooses the inputs to change and names the scenario. The business decides who may do this. If every question could create a scenario, there would soon be many versions of the same figure. Many clients would prefer a few agreed scenarios that everyone uses rather than a proliferation.

If you write code, there is a short way to say all this: a figure is an object, not text, and this approach has a connection to object oriented programming. Section 13.2 explains that important connection.

Citation: Berlin, Isaiah. "On the Pursuit of the Ideal." *The New York Review of Books*, 17 March 1988. https://www.nybooks.com/articles/1988/03/17/on-the-pursuit-of-the-ideal/
