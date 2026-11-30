# The Capstone
## A data-driven opinion: your final evaluative exercise

The capstone stands in for a final exam. You take a cultural conversation you care about, run the tools you've learned on it, and **argue from what you find**, for a reader who needs to see it. It's where the whole course has been heading: *frequency → sentiment → topics*, then the harder human work of saying what the numbers mean and where they mislead.

**Assigned Wed 12/2.** **Proposal due Fri 12/4** · **presentations Wed 12/16 and Fri 12/18** · **notebook + essay due Fri 12/18.** Reflection 3, your final self-evaluation, is also due Fri 12/18, and the capstone is the biggest piece of evidence you'll cite in it.

You hand in three things, all about the **same** dataset:

- **A notebook**: your analysis, with `#comments` that show your thinking.
- **A short essay** (about 800–1,200 words): your data-driven opinion, argued from the notebook and written for a reader you name.
- **A short presentation** (about 6 minutes) in one of the last two classes: one finding and one thing your tools got wrong.

This is HW4's B4 and C2 at full size. In HW4 you wrote "your capstone in miniature"; this is the real thing.

---

## Start here

### The proposal (due Fri 12/4)
One short paragraph, uploaded to **TCU Online → Assignments → Capstone proposal** by the start of class on Fri 12/4. Tell me:

- **which dataset**: your own, ideally, or the provided corpus;
- **your question**: the humanistic question you're actually curious about;
- **which lenses** (frequency, sentiment, topics) you expect to use, and why;
- **one limitation** you already know you'll have to be honest about;
- *optional:* **who needs to see what you find.** We take this up on Mon 12/7 (Going Public), so a guess is fine.

The proposal isn't a contract. Questions shift once you're in the data, and that's fine: you'll look back at it in HW4 C2, due Mon 12/7, once you've run all three lenses yourself. The proposal exists so I can point you somewhere useful before the work sessions.

---

## Your dataset

Analyze real human language about something you care about, ideally **your own dataset**: the one you collected and cleaned in the Day 12 workshop (Fri 11/13) and carried through HW3 and HW4. Comments on a news video or post, song lyrics by an artist, reviews, a public figure's speeches, forum threads: any of these work. If your own data didn't come together, the [provided Ten Commandments comments](https://github.com/TCU-DCDA/WRIT20833_2026/blob/main/notebooks/data/README.md) are a ready fallback.

The question that drives the capstone: **what is this conversation actually about, how do the people in it feel, and where do they disagree?**

*Stylometry, measuring a writer's style, gets a short preview in class on Fri 12/4. It isn't a capstone option this term.*

---

## The notebook: analyze your data

A reader should be able to follow your notebook from raw text to a claim. There's no one right shape, but a strong capstone notebook does roughly this:

- **Load and look.** Read your data in with pandas, show its size and a few rows, and say in a `#comment` what it *is* and where it came from.
- **Clean, and say what you changed.** Cleaning is already interpretation. Note what you dropped or standardized and what that choice might hide. (Remember HW3: clean, but keep punctuation for sentiment.)
- **Run at least two of the three lenses, and bring them together.** Frequency shows which words dominate (HW2). Sentiment shows how the crowd feels, with VADER (HW3). Topics show which sub-conversations cluster, with Gensim LDA (HW4). Using all three and joining them, for example `df.groupby("topic")["sentiment"].mean()` as in HW4 B3, is the fullest version and the one the course is built toward.
- **Close → distant → close.** Don't stop at the totals. Read a few **individual** texts by hand (the extremes, a surprising case, one the tool labeled oddly) and check the numbers against them. The Day 18 lab, [Integration: Close → Distant → Close](https://colab.research.google.com/github/TCU-DCDA/WRIT20833_2026/blob/main/notebooks/codeAlongs/WRIT20833_Integration_2026.ipynb), walks through this move once on class data.
- **One honest limit, shown in code.** Find a place the tools mislead (a vague topic, a sentiment score you distrust, an empty or fragment comment) and show how you'd check it by hand. The one-page routine [Checking the Machine](https://github.com/TCU-DCDA/WRIT20833_2026/blob/main/materials/Checking_the_Machine.md) covers this: sample, judge first, compare, then keep, narrow, or decline your claim.

**On borrowed code (it's expected).** Almost nobody writes VADER, Gensim, `Counter`, or pandas from scratch; you *use* them. Borrowing a tool, a Stack Overflow snippet, or AI-written code is normal in this course. The rule is **understanding, not avoidance**: you should be able to explain any code you submit, and **note in a `#comment` where you used AI and what you changed**, e.g. `# AI-assisted: asked for a groupby by topic; I renamed the columns`. (See the AI policy in the [syllabus](https://github.com/TCU-DCDA/WRIT20833_2026/blob/main/SYLLABUS_2026.md).)

---

## The essay: your data-driven opinion

About **800–1,200 words** (a guide, not a quota). Argue **one claim** about your conversation, grounded in specifics from your notebook: a word that won by frequency, a topic and the label you gave it, an average sentiment, a comment you read closely. The essay is where the *opinion* in "data-driven opinion" lives. The numbers are your evidence, not your conclusion.

**Write for a reader you name.** Pick someone outside this class who needs to see what you found: a school board, a newsroom, a fan community, the people in your data. Say who it is near the start of the essay, and write so that reader could act on it. This is the question from Going Public (Mon 12/7): *what did your analysis find that someone outside this room needs to see? Who are they, and what should they do once they've seen it?*

Hold yourself to the course's standard:

> **Give voice to the people in your data, including their disagreements, and show where your tools risked flattening them.**

A strong essay:

- **Makes an argument**, not a summary. You chose this reading, so own it. "Let the data speak for itself" is a trap: data never speaks; *you* speak, having chosen.
- **Preserves the quarrel.** If your crowd is split, say so. Don't let a near-zero average report a false calm over a real fight. The disagreement is the finding, not noise to average away.
- **Passes the politician test.** Never write a sentence about your commenters that you'd roll your eyes at from a politician. "The commenters feel…" flattens a split crowd into one voice, and your own numbers know better.
- **Names its limits.** What did your method flatten or miss? Where would you distrust your own result? Naming this makes the essay stronger.

**Write it in your own voice.** You may use AI for help with code and for feedback on a draft, but **the writing itself must be yours.** You find your voice in the work of choosing your own words, and that's the one thing the tools can't give back.

---

## The presentation (Wed 12/16 or Fri 12/18)

A short, low-stakes share: about 6 minutes plus a question or two. Cover your dataset and question, **one finding**, and **one thing your method got wrong.** No slides required; walk us through a cell or two of your notebook.

Half the class presents Wednesday and half Friday: volunteers first, then a sign-up in class. Your notebook and essay are due Friday either way.

---

## Peer review (Mon 12/14)

You'll trade drafts with a partner, then run through your talks. Read your partner's essay and notebook with three questions:

- **The claim.** Can you say their argument in one sentence? If not, show them where you lost it.
- **The evidence.** Point to one number or comment that convinced you, and one claim that needs more support or a check by hand.
- **The reader.** Who is the essay written for? Would that reader know what to do with it?

Then each of you gives your 6-minute talk to the other, and your partner tells you the one finding they'll remember.

---

## Timeline

- **Wed 12/2 (Day 17):** capstone assigned.
- **Fri 12/4 (Day 18):** Integration lab; stylometry preview. **Proposal due.**
- **Mon 12/7 (Day 19):** Going Public; checking results by hand. HW4 due (including C2, your look back at the proposal).
- **Wed 12/9 (Day 20):** work session 1, with support.
- **Fri 12/11 (Day 21):** work session 2.
- **Mon 12/14 (Day 22):** work session 3, **peer review**, presentation run-through.
- **Wed 12/16 (Day 23):** **presentations, day 1.**
- **Fri 12/18 (Day 24):** **presentations, day 2** and course wrap. **Capstone due · Reflection 3 due.**

---

## How it's evaluated (ungrading)

Like everything in this course, the capstone gets one of three plain-language marks, for **engagement, reflection, and growth**, not for whether your code or analysis came out "right." A finding that didn't hold up, paired with a clear account of what you tried and learned, **meets expectations.** This is the most heavily weighted single piece in the final holistic judgment (see the syllabus), so it's worth your real effort, but "effort" here means honest thinking made visible, not polish.

- **Exceeds expectations:** integrates the lenses into a genuine argument for a real reader; returns to individual voices; names its own limits with insight; takes an intellectual risk.
- **Meets expectations** *(the expected standard, and a success)*: does the analysis with honest engagement, draws a grounded claim, and is candid about at least one thing the tools got wrong.
- **Does not yet meet expectations:** missing, minimal, or a summary with no argument and no reckoning with limits.

**TCU Core (CSV).** The capstone is the central evidence for this course's **Citizenship & Social Values** credit: forming, arguing, and reflecting on an **evidence-based opinion about a real public debate**, while representing the values and voices of a community in disagreement responsibly.

---

## Submit checklist

Before you turn in your notebook and essay (**TCU Online → Assignments → Capstone: notebook + essay**):

- My notebook loads my data, runs **at least two** of the three lenses, and **brings them together**.
- I **returned to individual texts** by hand (close → distant → close), not just the totals.
- I named **at least one limit**, a place my tools mislead, and showed how I'd check it.
- I used **`#comments` throughout**, wherever a choice or question came up, and noted **where I used AI** and what I changed (`# AI-assisted: …`).
- I **ran every cell.** Where something still breaks, a `#comment` says what I tried and what I learned. Errors are part of the work here, not something to hide or delete.
- My essay (about 800–1,200 words) makes **one argument** for **a reader I name**, grounded in specifics from the notebook; it **preserves any disagreement** in my data and is honest about what my method flattens.
- The **writing is my own voice.** AI for code and feedback is fine; the prose is mine.
- I'm ready to share **one finding and one thing my tools got wrong** on my presentation day.

---

*This assignment is a working plan and may be adjusted to fit the class's pace; any changes are announced in class and on TCU Online.*
