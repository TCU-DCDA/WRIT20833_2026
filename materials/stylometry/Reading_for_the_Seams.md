# Reading for the Seams: Hearing Human, AI, and Edited-AI Writing

> **Optional.** A companion to the [stylometry preview notebook](https://colab.research.google.com/github/TCU-DCDA/WRIT20833_2026/blob/main/materials/stylometry/WRIT20833_Stylometry_Reading_Seams_2026.ipynb)
> from Fri 12/4 (Day 18). Nothing here is submitted, and stylometry isn't a capstone option this term.

---

## The idea

AI-assisted writing rarely gives itself away with mistakes. It gives itself away with **smoothness**: a
predictable overall shape (praise, then a softened critique, then a tidy menu of options, then a
permission-giving close) and small habits inside the sentences (language that makes things feel easy,
balanced low-friction phrasing). Human writing tends to show up as **friction**: compression, idiom,
specialist vocabulary, details that only someone in that place would know.

Reading for the seams means reading a text for where the smoothness stops and the friction starts. You
can do it two ways: by hand (**close reading**), and by measurement (**distant reading**, which is what
the notebook does). It's ML4's *eloquence is not evidence* again, moved from AI code to AI prose: once
fluent writing is free, the reader's defense is learning to read past it.

**Hold every conclusion loosely.** AI detectors are unreliable and are known to flag non-native English
writers unfairly. The point is to hear voice and averaging, not to catch anyone.

---

## Try it by hand (about 15 minutes, no code)

If you haven't run the notebook yet, run it first: its text A is the passage below, and reading this
section first gives away the reveal.

The passage is an email that started as an AI draft and was then edited by a person:

> Your line about AI writing being standardized and averaged is one of the stronger moments in the
> piece, but my editor flagged that readers may want a concrete picture of what that actually looks like
> on the page. Could you share a quick example or two? Anything that comes to mind: a turn of phrase AI
> keeps reaching for, a structural tic, a passage you have encountered in student work that gave it
> away.

1. **Make an attribution map.** Go phrase by phrase and mark each one: likely AI, likely human, or
   mixed. Give a one-line reason for each. A few rows in a notebook or on paper is plenty.
   - Segment: "one of the stronger moments in the piece" · Likely: ? · Reason: ?
2. **Sort scaffolding from texture.** Which parts hold the email up (the order of moves, the politeness)?
   Which parts sound like one particular person?
3. **Compare.** Read [`ai_voice_claude_analysis.pdf`](https://github.com/TCU-DCDA/WRIT20833_2026/blob/main/materials/stylometry/ai_voice_claude_analysis.pdf),
   an AI model doing this same close reading of this same email. Where does your map agree with it? Note
   that the PDF ends by warning against overclaiming. Did it follow its own advice?

---

## How the hand reading and the notebook fit together

The notebook measures four things: function-word share (the *Term Frequency* stopwords, now counted
instead of thrown away), type-token ratio, average sentence length, and hedging phrases. Your hand reading
is the "close" end of the same loop you used in the Integration lab: read closely, measure at a distance,
then go back to the text and ask whether the number earned its claim.

Two questions worth carrying out of both:

- **Where did the numbers and your ear disagree?** That disagreement is the interesting part, not a
  mistake to hide.
- **Who chose the features?** The notebook's hedge list was partly copied out of the texts it measures.
  Any list like that writes someone's beliefs about "what AI sounds like" into the tool.

---

## If you want to go further

- Run the notebook's Playground on your own writing: a paragraph you wrote, and a chatbot's rewrite of it.
- Try a piece of formal human writing (a policy statement, a textbook paragraph). If it reads as
  "AI-like," what were the features really detecting?
