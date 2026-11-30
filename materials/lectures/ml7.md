# NLP & Topic Modeling

## The machine clusters the words — you name the meaning

<!-- meta: Day 16 · the through-line -->

<!-- layout: split -->

![A scholar sorting letters into ribbon-bound stacks by theme](materials/lectures/images/ml7_title.jpg)

<!-- slide:
Counting words asked *what appears most?*
Sentiment asked *what emotional tone appears?*

Topic modeling asks: **what might these texts be about?**

**Distant reading** finds patterns across many texts.
**Close reading** examines particular texts in detail.

*Find a pattern, then read to test it.*

::: notes
Rewritten 2026-11-26/29 from the original ML7 (in this file's git history). The opening connects close and distant reading to the counting and sentiment work already taught. Original title illustration: materials/lectures/images/ml7_title.jpg.
-->

## You already do this — instantly

<!-- slide:
Drop into a conversation halfway through and you figure out
what it's about in seconds.

Somebody says *win* and *lose*. Sports—or politics?
*Goal*, *team*, *coach* suggest sports.
*Vote*, *candidate*, *election* suggest politics.

You read the **repeated words**, the **keywords**, the **tone**,
and you infer the subject without anyone announcing it.
-->

<!-- slide:
And when you can't tell, you do the one thing that matters most:

### You ask.

*"Wait — the game or the election?"*

We'll ask a machine to look for word patterns that suggest a subject.
But our topic model cannot ask the speaker what they mean.

*Keep that difference in mind when its output looks convincing.*
-->

## NLP and the limits of word counts

<!-- layout: split -->

<!-- slide:
**NLP—natural language processing—uses computers to work with human language.**
Spam filtering, translation, and topic modeling are examples.

You bring tone of voice, facial expression, cultural memory, and the prior
conversation to a sentence. You can also ask *"what do you mean?"*

Our topic model receives **word counts for each document**.
This **bag-of-words** representation keeps the words and their counts,
but discards their order.

*That is a limit of the method we're using. Other NLP methods can use
word order and broader context.*

::: notes
Bag-of-words assumptions: Blei, Ng & Jordan, Latent Dirichlet Allocation (2003), pp. 994–996. https://www.jmlr.org/papers/volume3/blei03a/blei03a.pdf . The limit described here belongs to this LDA pipeline, not to every NLP method.
-->

<!-- slide:
The same words can carry different meanings:

- **Ambiguity:** *"I saw her duck"* — the bird, or the motion?
- **Slang:** *"That's sick"* — disgust, or delight?
- **Sarcasm:** *"Oh, great, another meeting"* — praise used to express frustration

*Word counts alone cannot tell us which meaning the speaker intended.*

![Two meanings of “I saw her duck”: a woman beside a duck, and the same woman ducking beneath a beam](materials/lectures/images/ml7_duck_ambiguity.jpg)

::: notes
Illustration generated with the built-in image_gen tool, using the original ML7 paintings as style references. Image: materials/lectures/images/ml7_duck_ambiguity.jpg (PNG master and full prompt in the instructor repo, materials/lectures/ml7_images/).
-->

## Organizing a library without reading the books

<!-- layout: split -->

<!-- slide:
Imagine sorting a library by the words on book covers without reading the books.
Which words tend to appear together?

A **document** is one unit of text we analyze—here, one comment.
A **corpus** is the collection of documents.

**Co-occurrence** means words appearing in the same document.
Repeated patterns across documents help the model estimate topics.

::: visual cooccurrence

::: notes
Document and corpus definitions: Blei, Ng & Jordan (2003), section 2. https://www.jmlr.org/papers/volume3/blei03a/blei03a.pdf . The four-document word-presence table is a constructed teaching example with shared win/lose vocabulary, not fitted model output.
-->

## What do these three comments share?

<!-- class: reveal -->

<!-- slide:
Name the subject before the colors appear.

![Three chat bubbles under the heading “Three comments. One topic.” Bubble 1: “The coach helped our team win the game.” Bubble 2: “Our team lost the game, but the coach made good decisions.” Bubble 3: “They coach the team before every game.” Footer: Constructed teaching example.](materials/lectures/images/ml7_chat_bubbles_plain.jpg)

::: notes
Constructed teaching example, not collected comments. Image: materials/lectures/images/ml7_chat_bubbles_plain.jpg (1671x941, the same box on both slides). Generated with the built-in image_gen tool; PNG master and prompt in the instructor repo, materials/lectures/ml7_images/. Ask: what subject do these three comments share? Let students answer before advancing; no one has to be told it is about a sports team. Then ask whether the three agree: one celebrates a win, one defends the coach after a loss, one only describes practice. A shared topic does not require a shared opinion.
-->

<!-- slide:
Green recurs together · gray is dropped · orange stays.

![The same three chat bubbles with each word colored. Coach, team, and game are green in all three bubbles. The stopwords the, our, but, they, and before are light gray. The remaining words, helped, win, lost, made, good, decisions, and every, are orange. Legend: gray Stopwords, green High co-occurrence, orange Low co-occurrence. Footer: Constructed teaching example.](materials/lectures/images/ml7_chat_bubbles_color_coded.jpg)

::: notes
Constructed teaching example, not collected comments. Image: materials/lectures/images/ml7_chat_bubbles_color_coded.jpg (1671x941, the same box on both slides). Generated with the built-in image_gen tool; PNG master and prompt in the instructor repo, materials/lectures/ml7_images/. Green: coach, team, and game occur together in all three comments. That repeated co-occurrence across documents is the kind of evidence a topic model works from. "Coach" is a noun in the first two comments and a verb in the third ("They coach the team"); our word-count preprocessing turns both into the same token, coach. Gray: stopwords (the, our, but, they, before; all on the course stopword list), removed before modeling. Orange: the content words that remain, each appearing in only one of these comments; that is what the legend's "Low co-occurrence" means here. The colors illustrate co-occurrence. They are not LDA topic probabilities, and no model was run. And the three still disagree: a shared topic does not require a shared opinion.
-->

## Organizing a library without reading the books

<!-- layout: split -->

<!-- slide:
**LDA (Latent Dirichlet Allocation)** is an **unsupervised machine learning**
method: it learns patterns from texts without examples already labeled by a person.

**Gensim** is the Python library—a collection of reusable code—we use to run LDA.

- A **topic** gives words probabilities—how likely they are to appear. We inspect the most likely words.
- A **document** mixes topics in different proportions, such as 70% one and 30% another.

::: visual mixture

::: notes
Topic mixtures: Blei, Ng & Jordan (2003), section 3. https://www.jmlr.org/papers/volume3/blei03a/blei03a.pdf . Gensim LdaModel: https://radimrehurek.com/gensim/models/ldamodel.html . The 70/30 mixture illustrates proportions already used in the course lecture, not a fitted result.
-->

## Shared words can belong to several topics

<!-- layout: split -->

<!-- slide:
**A word can be likely in several topics.** *Win* and *lose* need not belong
exclusively to sports or politics.

For each word occurrence, LDA combines the word's probability in each topic
with the document's estimated topic mixture.

Other words in the document help shape that mixture. It still ignores word order;
it is not recognizing what *win* means.

*“Win, lose” alone gives little evidence for choosing between these topics.*

::: visual crossover

::: notes
Blei, Ng & Jordan (2003), section 3 and equation 6: word-topic assignment depends on the topic-word probabilities and the document topic mixture. https://www.jmlr.org/papers/volume3/blei03a/blei03a.pdf . The examples are constructed to illustrate shared vocabulary; they are not model predictions. A shared word does not by itself establish multiple subjects in a document. Short, otherwise uninformative documents may leave the model uncertain even if it returns a confident-looking mixture. Topic priors and the learned corpus patterns also affect that estimate.
-->

## The machine clusters; you name

<!-- layout: split -->

<!-- slide:
The name **Latent Dirichlet Allocation** describes the model's approach:

- **Latent:** hidden. Topics are estimated from the words, not supplied.
- **Dirichlet:** a way of describing mixtures whose shares add to 100%.
- **Allocation:** assigning words to topics.

We inspect a topic through its most likely words. Here is a constructed example:

> Topic 3: *money, dream, green, light, decay, gold.*

**The model supplies word probabilities. It does not supply a topic name.**
“The American Dream” would be a reader's interpretation.

::: notes
Latent topics, Dirichlet-distributed mixtures, and word-topic assignments: Blei, Ng & Jordan (2003), section 3. https://www.jmlr.org/papers/volume3/blei03a/blei03a.pdf . The vocabulary is a constructed illustration from the original course lecture, not a fitted topic or an extract from The Great Gatsby.
-->

<!-- slide:
If you've read *The Great Gatsby*, the words may suggest the American Dream.
Another reader may see wealth and decay instead.

**Interpretation is the humanist's job.** Your background and research question
shape the label you choose.

For your own model, check each label against comments, including ones that do not fit.
Two readings can be defensible when each is supported by the text.

### A label is an interpretation you must support.

::: visual interpretation

::: notes
The two labels are possible human interpretations of a constructed word list. They are not algorithm-generated labels or claims about a fitted corpus.
-->

## There is no correct number of topics

<!-- layout: split -->

<!-- slide:
Before training—fitting the model to the texts—you set **`num_topics`**:
the number of topics you want LDA to estimate.

Here we add a third subject, food. Too few topics can merge distinct subjects. Too many can split a useful
theme into fragments.

The model does not discover a single correct topic count for you.

::: visual topic_count

::: notes
num_topics is the requested number of latent topics: Gensim LdaModel parameter documentation. https://radimrehurek.com/gensim/models/ldamodel.html . The 2/3/6 comparison shows schematic top-word lists using the same eight-word vocabulary, with win/lose permitted in multiple topics. It is not fitted LDA output or an exclusive partition of the vocabulary.
-->

<!-- slide:
There is no single guaranteed count, but some choices serve your question
better than others.

Compare a few nearby topic counts. Read the top words **and** example comments.
Can you explain each topic clearly? Do the comments support your labels?

**Choosing the number of topics is a research decision you justify.**

*A setting you chose helps shape the result. Report the choice and why you made it.*
-->

<!-- slide:
A **model** is a deliberate simplification built for a purpose.
Think of a model airplane: small enough to examine, with many details left out.

A wind-tunnel model preserves wing shape to test airflow.
A display model preserves appearance. Different questions require different details.

In topic modeling, `num_topics` sets how many patterns the model can represent.
It changes the level of detail you ask for.

### Every model leaves things out. Ask what it is for.

![Two model airplanes on a workbench: a bare wind-tunnel model and a painted display model, with a full-size plane outside the window](materials/lectures/images/ml7_airplane_sq.jpg)

::: notes
Original course illustration: materials/lectures/images/ml7_airplane_sq.jpg.
-->

## When one debate fights back

<!-- layout: split -->

<!-- slide:
A **toy corpus** is a small, simplified collection made for demonstration.
Our first example has fifteen invented comments about sports, music, and food,
with deliberately distinct vocabulary. LDA separates them cleanly.

**That clarity is a setup.**

The next example has eleven invented comments modeled on the Texas
Ten Commandments debate. They share words because they discuss the same issue.

### We still ask for three topics. What can LDA distinguish within one debate?

::: visual toy_output

::: notes
Constructed 15-comment and 11-comment examples: notebooks/codeAlongs/WRIT20833_Topic_Modeling_Gensim_2026.ipynb, Parts 1 and 3. Neither demonstration uses collected comments. Toy corpus topics: Actual output from notebooks/codeAlongs/WRIT20833_Topic_Modeling_Gensim_2026.ipynb, reproduced by the instructor repo's materials/lectures/ml7_images/verify_topic_output.py (gensim 4.4.0, numpy 2.5.5, Python 3.12; num_topics=3, random_state=42, passes=10). Other gensim or numpy versions may return different topics; rerun before class in the course environment.
-->

<!-- slide:
Here are the three topics LDA returned for the debate comments.

**Try naming each one.**

The lists look tidy. Each seems to suggest a theme.

Before accepting a label, we need to check which comments the model grouped under it.

::: visual debate_output

::: notes
Debate topics: Actual output from notebooks/codeAlongs/WRIT20833_Topic_Modeling_Gensim_2026.ipynb, reproduced by the instructor repo's materials/lectures/ml7_images/verify_topic_output.py (gensim 4.4.0, numpy 2.5.5, Python 3.12; num_topics=3, random_state=42, passes=10). Other gensim or numpy versions may return different topics; rerun before class in the course environment. Ask students to name each topic before advancing. Most will produce plausible labels; that plausibility is the point of the next slide.
-->

<!-- slide:
Each comment was assigned mostly to one topic (86–90%). The model looks confident.

But the comments in a topic take **opposing sides**.

And each word list mostly repeats a **single comment**. All six words in Topic 2
come from *"Morals matter…"* Of the 50 words left after removing stopwords,
45 appear only once, leaving little shared vocabulary to group.

### The top words suggested labels the comments do not support.

::: visual debate_comments

::: notes
Dominant-topic shares from get_document_topics on the same run. Topic 0 also holds "Finally some common sense values in our schools" and "My kids should learn this at home, not at school." Topic 2 also holds "God and country, that's what built this nation." Topic 1 holds "Whose religion gets to decide?" and "Put the Constitution in classrooms, not commandments." Stance readings are ours, not the model's. No lemmatizing: school/schools and classroom/classrooms count as different words. Actual output from notebooks/codeAlongs/WRIT20833_Topic_Modeling_Gensim_2026.ipynb, reproduced by the instructor repo's materials/lectures/ml7_images/verify_topic_output.py (gensim 4.4.0, numpy 2.5.5, Python 3.12; num_topics=3, random_state=42, passes=10). Other gensim or numpy versions may return different topics; rerun before class in the course environment.
-->

<!-- slide:
That is what we mean by **muddy** output: LDA returns the number of topics we
asked for, but the topics do not hold together as themes when we read the texts.

Some overlap is normal in a single debate. Eleven short comments also limit the evidence;
this demo cannot separate those effects or prove that the debate has no themes.

### Three requested topics do not guarantee three meaningful themes.

*Read the comments before deciding whether the model's patterns are useful.
HW4 applies the method to comments you collected.*

![A scholar trying to sort tangled sage, ochre, and clay yarn into three baskets, with every color crossing into every basket](materials/lectures/images/ml7_tangled_topics.jpg)

::: notes
Both sample size and overlapping vocabulary affect the demonstration; it does not isolate their contributions. Illustration generated with the built-in image_gen tool. Image: materials/lectures/images/ml7_tangled_topics.jpg (PNG master and full prompt in the instructor repo, materials/lectures/ml7_images/).
-->

<!-- slide:
**Stochastic means the method uses randomness.**
Our LDA implementation starts with random guesses and refines them.
Different starting guesses can produce different topic groupings from the same texts.

A **random seed** is a number used to repeat those random choices.
Setting **`random_state=42`** supplies that seed; 42 is not a topic count or a score.

Keep the data, settings, and software the same to make a run repeatable.
Changing the seed or software can change the result.

*Repeatable does not mean correct. It lets us examine the same result together.*

::: notes
Gensim documents random_state as a seed or RandomState object used for reproducibility. https://radimrehurek.com/gensim/models/ldamodel.html . The accompanying course notebook explains random starting guesses and version-sensitive results.
-->

## One subject, many threads

<!-- layout: split -->

<!-- slide:
Most collections you build share one subject: every comment is about
the same film, the same law, the same event.

That shared subject is the background, not the finding.
Topic modeling earns its keep by surfacing the **threads inside it**.

Everyone reviewing *Up* discusses the same film. Some write about loss,
some about family, some about where the film sits in Pixar's history.

**First remove the words nearly every document shares** (*up, movie, film, carl*),
or they crowd the top of every topic.

::: visual threads

::: notes
Added 2026-11-30 as the positive half of the debate lesson: the Ten Commandments demo shows a single-subject collection going muddy; this shows what a single-subject collection can yield with enough text. The word clusters are invented for teaching, not output from any real review corpus. Pixar history: Disney's acquisition of Pixar closed in 2006; Up was released in 2009, so the third thread is reviewers placing Up in the studio's history, and appears only if reviewers write about it. Which words to treat as shared depends on the corpus: if "pixar" appears in nearly every review, it carries no signal and belongs on the stopword list too.
-->

<!-- slide:
Is *Up* a good movie? That is a question of **stance**, not topic.
Praise and complaint words (*great, boring, masterpiece*) turn up in reviews
about every part of the film, so LDA rarely sorts reviews by them.

**Sentiment measures how people feel.
Topic modeling shows what they are talking about when they feel it.**

Use both: score each review with VADER, then compare sentiment across topics.
Are reviews in the grief thread more positive than the rest?

*A thread appears only when many documents use its words together. Short or few texts may not show one.*

::: notes
Connects ML7 back to the sentiment work already taught. The comparison is a capstone-ready move: dominant topic per document from get_document_topics, VADER compound score per document, then a groupby. Do not promise that a given corpus will separate this way; the debate demo above is the counterexample.
-->

## What the model can't hear

<!-- layout: split -->

<!-- class: wide-img -->

<!-- slide:
Topic modeling lets us compare patterns across hundreds of documents.
But its reach depends on what we collected and how we interpret it.

- **Whose text got counted?** Private, deleted, or uncollected comments
  cannot influence a model that never receives them.
- **Who decides what it means?** Humans name the topics.
  Ask whose experience and categories shape those names.
- **What does it miss?** Word counts omit order, tone, and surrounding context,
  which can change how we read a sentence.
-->

<!-- slide:
LDA uses one set of topic-word patterns across the collection.
It does not know when a word's meaning changes with speaker, situation, or time.

Treat the model as a **map**: a simplified guide to the texts, useful for deciding
where to look more closely.

*Writer Jorge Luis Borges imagined a map as large as the empire it represented.
A useful map leaves details out; a useful model does too.*

### Find a pattern. Read the texts. Decide what the evidence supports.

![A painted diptych of one river valley. Left: an enormous parchment map, drawn at full size, lies over the whole valley, its inked river, bridge, trees, and towered town on top of the real ones; a torn edge lifts to show real grass, road, and river underneath, where small travelers walk. Right: over a traveler's shoulder, a small parchment map held in two hands shows only a river line, a bridge symbol, a few town marks, and one red route, with the same valley, bridge, and town beyond.](materials/lectures/images/ml7_borges_map_diptych.jpg)

::: notes
Shared topic-word distributions: Blei, Ng & Jordan (2003), section 3. https://www.jmlr.org/papers/volume3/blei03a/blei03a.pdf . Map analogy: Jorge Luis Borges, On Exactitude in Science (also referenced in the original course lecture). Illustration: a diptych after Borges, a one-to-one map lying over the valley it represents (left) beside a small traveler's map of the same valley that keeps only river, bridge, town, and route (right). Generated with the built-in image_gen tool. Image: materials/lectures/images/ml7_borges_map_diptych.jpg (PNG master and prompt in the instructor repo, materials/lectures/ml7_images/).
-->
