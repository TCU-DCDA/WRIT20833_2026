# NLP & Topic Modeling

## The machine clusters the words — you name the meaning

<!-- meta: Day 16 · Draft · 2026-11-26 -->

<!-- layout: split -->

![A scholar sorting letters into ribbon-bound stacks by theme](materials/lectures/images/ml7_title.jpg)

<!-- slide:
Counting words asked *what appears most?*
Sentiment asked *what emotional tone appears?*

Topic modeling asks: **what might these texts be about?**

**Distant reading** finds patterns across many texts.
**Close reading** examines particular texts in detail.

*Find a pattern, then read to test it.*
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
-->

<!-- slide:
The same words can carry different meanings:

- **Ambiguity:** *"I saw her duck"* — the bird, or the motion?
- **Slang:** *"That's sick"* — disgust, or delight?
- **Sarcasm:** *"Oh, great, another meeting"* — praise used to express frustration

*Word counts alone cannot tell us which meaning the speaker intended.*

![Two meanings of “I saw her duck”: a woman beside a duck, and the same woman ducking beneath a beam](drafts/ml7_visual_draft_2026-11-26/assets/ml7_duck_ambiguity.jpg)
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
-->

## What do these three comments share?

<!-- slide:
Name the subject before the colors appear.

![Three chat bubbles under the heading “Three comments. One topic.” Bubble 1: “The coach helped our team win the game.” Bubble 2: “Our team lost the game, but the coach made good decisions.” Bubble 3: “They coach the team before every game.” Footer: Constructed teaching example.](drafts/ml7_visual_draft_2026-11-26/assets/ml7_chat_bubbles_plain.jpg)
-->

<!-- slide:
Green recurs together · gray is dropped · orange stays.

![The same three chat bubbles with each word colored. Coach, team, and game are green in all three bubbles. The stopwords the, our, but, they, and before are light gray. The remaining words, helped, win, lost, made, good, decisions, and every, are orange. Legend: gray Stopwords, green High co-occurrence, orange Low co-occurrence. Footer: Constructed teaching example.](drafts/ml7_visual_draft_2026-11-26/assets/ml7_chat_bubbles_color_coded.jpg)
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
-->

<!-- slide:
Here are the three topics LDA returned for the debate comments.

**Try naming each one.**

The lists look tidy. Each seems to suggest a theme.

Before accepting a label, we need to check which comments the model grouped under it.

::: visual debate_output
-->

<!-- slide:
Each comment was assigned mostly to one topic (86–90%). The model looks confident.

But the comments in a topic take **opposing sides**.

And each word list mostly repeats a **single comment**. All six words in Topic 2
come from *"Morals matter…"* Of the 50 words left after removing stopwords,
45 appear only once, leaving little shared vocabulary to group.

### The top words suggested labels the comments do not support.

::: visual debate_comments
-->

<!-- slide:
That is what we mean by **muddy** output: LDA returns the number of topics we
asked for, but the topics do not hold together as themes when we read the texts.

Some overlap is normal in a single debate. Eleven short comments also limit the evidence;
this demo cannot separate those effects or prove that the debate has no themes.

### Three requested topics do not guarantee three meaningful themes.

*Read the comments before deciding whether the model's patterns are useful.
HW4 applies the method to comments you collected.*

![A scholar trying to sort tangled sage, ochre, and clay yarn into three baskets, with every color crossing into every basket](drafts/ml7_visual_draft_2026-11-26/assets/ml7_tangled_topics.jpg)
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
-->

## What the model can't hear

<!-- layout: split -->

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

![A painted diptych of one river valley. Left: an enormous parchment map, drawn at full size, lies over the whole valley, its inked river, bridge, trees, and towered town on top of the real ones; a torn edge lifts to show real grass, road, and river underneath, where small travelers walk. Right: over a traveler's shoulder, a small parchment map held in two hands shows only a river line, a bridge symbol, a few town marks, and one red route, with the same valley, bridge, and town beyond.](drafts/ml7_visual_draft_2026-11-26/assets/ml7_borges_map_diptych.jpg)
-->
