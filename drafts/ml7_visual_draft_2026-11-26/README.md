# ML7 — NLP & Topic Modeling — Visual & Clarity Draft — 2026-11-26

Open `ML7_Visual_Draft_2026-11-26.deck.html` in a browser. Images are embedded, so the deck presents offline. Use the arrow keys or click to advance. The draft now has 20 slides: the original sequence, a crossover explanation after the topic-mixture example, and a three-slide debate demonstration built on actual notebook output (slides 14–17). Reading Room styling and both existing paintings are retained.

The terminology review now defines close and distant reading, NLP, bag of words, document, corpus, co-occurrence, LDA, unsupervised machine learning, Gensim/library, topic mixtures, latent, Dirichlet, allocation, training, `num_topics`, model, toy corpus, stochastic, and random seed/`random_state` at the point they are used. The Dirichlet explanation stays at the level of proportions that add to 100%, without introducing the underlying mathematics.

The revisions also distinguish this word-count method from NLP generally, identify the Gatsby vocabulary as constructed, tie labels to textual evidence, avoid treating any topic count as equally useful, and explain why a tiny overlapping sample cannot establish that a debate has no themes. Slide 18 (formerly 15) distinguishes randomness from repeatability and explains the role of the seed 42.

Shared vocabulary is introduced through sports and politics: both can include “win” and “lose.” The co-occurrence table and topic-mixture word lists now include these crossovers. New slide 8 explains that words can have probability in multiple topics and that each occurrence's topic estimate depends on both topic-word probabilities and the document mixture. Document-wide vocabulary supplies evidence; LDA does not use word order or recognize meaning. Shared words alone do not prove a document is mixed-topic, and overlap by itself does not invalidate topics. The original notebook's deliberately separate sports/music/food demonstration remains accurately described on slide 14; it has not been altered.

Slides 14–17 now show actual LDA output from the notebook instead of describing it. Slide 14 shows the clean toy-corpus topics and ends on the question. Slide 15 shows the three debate topics and asks students to name them; the lists look tidy. Slide 16 reveals that each topic groups comments from opposing sides and that each word list mostly repeats one comment (45 of 50 words appear once). Slide 17 defines muddy output, keeps the sample-size caveat, and carries the yarn painting and the HW4 note. The numbers come from gensim 4.4.0 / numpy 2.5.5 / Python 3.12 and may differ in other versions; `verify_topic_output.py` reproduces them (gensim does not yet install on Python 3.14). Rerun it in the course environment before class.

The review found eight useful places to make the lesson more visible:

| Slide | Added support | Teaching purpose |
| --- | --- | --- |
| 5 | Matching oil-painted diptych of a duck and a woman ducking | Makes the ambiguity in “I saw her duck” immediate. |
| 6 | Editable word-presence table | Shows co-occurrence rather than only describing it. |
| 7 | Editable stacked bar showing a 70/30 topic mixture | Distinguishes a mixture of topics from a single category. |
| 8 | Shared-word examples in a native table | Explains how “win” can appear in sports and politics topics without belonging exclusively to either. |
| 10 | One word cluster with two possible reader labels | Makes interpretation visibly separate from the algorithm's output. |
| 11 | Editable comparison of 2, 3, and 6 topics using the same eight-word vocabulary | Shows merging and fragmentation while allowing words to appear in multiple topics. |
| 14–16 | Actual topic lists and comment assignments from the notebook | Lets students try labels, then test them against the comments. |
| 17 | Matching oil painting of tangled yarn crossing three baskets | Gives overlapping vocabulary a memorable visual form. |

All invented teaching examples are visibly labeled as illustrative or schematic. They are not claimed to be model results. The topic-count comparison uses 2, 3, and 6 as a compact illustration of merging and fragmentation.

The new paintings use the built-in image-generation tool, with the original title and airplane paintings as style references. Their saved paths and full prompts are in `image_prompts.json`; the generated PNGs are in `assets/` as masters. The deck embeds JPG copies (quality 80, 1200 px, about 480 KB each) so it stays under 3 MB. The charts and tables are native HTML rather than images.

Edit `ML7_Visual_Draft_2026-11-26.md` for slide text. Edit the visual definitions and draft-only CSS in `build_draft.py` for tables, charts, and layouts. Rebuild with `python3 drafts/ml7_visual_draft_2026-11-26/build_draft.py` from the repository root. This writes only the draft HTML and does not rebuild the published site.

The Markdown is now a standalone slide source; the original lecture prose remains in the untouched course reading. Source references are attached to relevant slides as hidden speaker notes.
