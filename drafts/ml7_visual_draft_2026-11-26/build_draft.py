"""Build only this isolated ML7 draft; never write the published deck or stylesheet.

Run from any directory: python3 <path-to-this-file>
The source retains the course's slide-block format, with native visual markers.
"""
from pathlib import Path
import base64
import html
import re
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / 'build'))
import build_lectures as deck


VISUALS = {
    'cooccurrence': '''<figure class="evidence cooccurrence">
      <h3>Which words travel together?</h3>
      <table aria-label="Constructed word-presence table. A contains goal, team, win; B contains goal, team, lose; C contains vote, candidate, win; D contains vote, candidate, lose. Win and lose appear in both sets of documents.">
        <thead><tr><th scope="col">Text</th><th scope="col">goal</th><th scope="col">team</th><th scope="col">vote</th><th scope="col">candidate</th><th scope="col">win</th><th scope="col">lose</th></tr></thead>
        <tbody>
          <tr><th scope="row">A</th><td class="present">●</td><td class="present">●</td><td>—</td><td>—</td><td class="present">●</td><td>—</td></tr>
          <tr><th scope="row">B</th><td class="present">●</td><td class="present">●</td><td>—</td><td>—</td><td>—</td><td class="present">●</td></tr>
          <tr><th scope="row">C</th><td>—</td><td>—</td><td class="present">●</td><td class="present">●</td><td class="present">●</td><td>—</td></tr>
          <tr><th scope="row">D</th><td>—</td><td>—</td><td class="present">●</td><td class="present">●</td><td>—</td><td class="present">●</td></tr>
        </tbody>
      </table>
      <p class="evidence-note">● = word present · — = absent<br>Constructed example, not model output</p>
    </figure>''',
    'mixture': '''<figure class="evidence mixture">
      <h3>One document, two topics</h3>
      <p class="chart-lead">A document can draw on both word clusters.</p>
      <div class="mixture-bar" role="img" aria-label="Illustrative document mixture: 70 percent Topic A and 30 percent Topic B">
        <span class="portion topic-a" style="width:70%">70%</span><span class="portion topic-b" style="width:30%">30%</span>
      </div>
      <table class="mixture-key"><tbody>
        <tr><th scope="row">Topic A</th><td>goal · team · <strong>win · lose</strong></td></tr>
        <tr><th scope="row">Topic B</th><td>vote · candidate · <strong>win · lose</strong></td></tr>
      </tbody></table>
      <p class="evidence-note">Illustrative proportions and word lists<br>The mix is estimated from all the words in the document.</p>
    </figure>''',
    'crossover': '''<figure class="evidence crossover">
      <h3>Same word, different company</h3>
      <table aria-label="Constructed documents illustrating how other words provide evidence about topics. Goal, team, win provides sports-related evidence; vote, candidate, win provides politics-related evidence; win, lose alone provides little evidence to distinguish them.">
        <thead><tr><th scope="col">Words in a document</th><th scope="col">Evidence favors</th></tr></thead>
        <tbody>
          <tr><td>goal · team · <strong>win</strong></td><td>Sports</td></tr>
          <tr><td>vote · candidate · <strong>win</strong></td><td>Politics</td></tr>
          <tr><td><strong>win · lose</strong></td><td>Little distinction</td></tr>
        </tbody>
      </table>
      <p class="evidence-note">Constructed examples, not fitted predictions<br>Sports and politics are our interpretive labels.</p>
    </figure>''',
    'interpretation': '''<figure class="evidence interpretation">
      <h3>One cluster, two readings</h3>
      <p class="word-cluster">money · dream · green<br>light · decay · gold</p>
      <table><tbody>
        <tr><th scope="row">Reader A</th><td>“The American Dream”</td></tr>
        <tr><th scope="row">Reader B</th><td>“Wealth and decay”</td></tr>
      </tbody></table>
      <p class="evidence-note">Constructed word list; possible human readings<br>The word list does not choose its label.</p>
    </figure>''',
    'topic_count': '''<figure class="evidence topic-count">
      <h3>Same vocabulary, different scale</h3>
      <table aria-label="Schematic top-word lists for two, three, and six topics using the same eight-word vocabulary. Win and lose can appear in more than one topic. These are illustrations, not fitted model results.">
        <thead><tr><th scope="col">Topics</th><th scope="col">Possible word lists</th></tr></thead>
        <tbody>
          <tr><th scope="row">2</th><td><span class="word-group">goal · team · vote · candidate · win · lose</span><span class="word-group">recipe · flavor</span></td></tr>
          <tr><th scope="row">3</th><td><span class="word-group">goal · team · win · lose</span><span class="word-group">vote · candidate · win · lose</span><span class="word-group">recipe · flavor</span></td></tr>
          <tr><th scope="row">6</th><td><span class="word-group">goal · win</span><span class="word-group">team · lose</span><span class="word-group">vote · win</span><span class="word-group">candidate · lose</span><span class="word-group">recipe</span><span class="word-group">flavor</span></td></tr>
        </tbody>
      </table>
      <p class="evidence-note">Schematic lists, not fitted results<br>One line per topic; shared words can recur.</p>
    </figure>''',
    'toy_output': '''<figure class="evidence model-output">
      <h3>Example 1: three distinct subjects</h3>
      <table aria-label="Actual LDA output for the fifteen-comment toy corpus. Topic 0: garlic, dinner, cheese, sauce, pasta, tomato. Topic 1: band, album, song, guitar, singer, played. Topic 2: game, team, fans, coach, players, stadium.">
        <thead><tr><th scope="col">Topic</th><th scope="col">Top six words</th></tr></thead>
        <tbody>
          <tr><th scope="row">0</th><td>garlic · dinner · cheese · sauce · pasta · tomato</td></tr>
          <tr><th scope="row">1</th><td>band · album · song · guitar · singer · played</td></tr>
          <tr><th scope="row">2</th><td>game · team · fans · coach · players · stadium</td></tr>
        </tbody>
      </table>
      <p class="evidence-note">Actual notebook output, Part 1 · num_topics=3, random_state=42<br>gensim 4.4.0 · your run may differ</p>
    </figure>''',
    'debate_output': '''<figure class="evidence model-output">
      <h3>Example 2: one shared debate</h3>
      <table aria-label="Actual LDA output for the eleven debate comments. Topic 0: schools, freedom, public, faith, everyone, one. Topic 1: religion, commandments, government, whose, decide, gets. Topic 2: kids, morals, matter, ever, today, need.">
        <thead><tr><th scope="col">Topic</th><th scope="col">Top six words</th></tr></thead>
        <tbody>
          <tr><th scope="row">0</th><td>schools · freedom · public · faith · everyone · one</td></tr>
          <tr><th scope="row">1</th><td>religion · commandments · government · whose · decide · gets</td></tr>
          <tr><th scope="row">2</th><td>kids · morals · matter · ever · today · need</td></tr>
        </tbody>
      </table>
      <p class="evidence-note">Actual notebook output, Part 3 · num_topics=3, random_state=42<br>gensim 4.4.0 · your run may differ</p>
    </figure>''',
    'debate_comments': '''<figure class="evidence model-output debate-comments">
      <h3>Which comments landed together?</h3>
      <table aria-label="Comments assigned mostly to Topic 0: The Ten Commandments belong in every classroom, period. Public schools serve everyone, not just one faith. Freedom of religion means freedom from it too. Comments assigned mostly to Topic 2: Morals matter and kids today need them more than ever. This is a clear violation of church and state. Keep it out. Honestly I have no strong opinion either way.">
        <tbody>
          <tr class="group"><th scope="rowgroup" colspan="2">Topic 0 · schools · freedom · public …</th></tr>
          <tr><td>“The Ten Commandments belong in every classroom, period.”</td><td>0.90</td></tr>
          <tr><td>“Public schools serve everyone, not just one faith.”</td><td>0.90</td></tr>
          <tr><td>“Freedom of religion means freedom from it too.”</td><td>0.86</td></tr>
          <tr class="group"><th scope="rowgroup" colspan="2">Topic 2 · kids · morals · matter …</th></tr>
          <tr><td>“Morals matter and kids today need them more than ever.”</td><td>0.90</td></tr>
          <tr><td>“This is a clear violation of church and state. Keep it out.”</td><td>0.89</td></tr>
          <tr><td>“Honestly I have no strong opinion either way.”</td><td>0.89</td></tr>
        </tbody>
      </table>
      <p class="evidence-note">Selected comments with their share for that topic<br>Same run as the previous slide · constructed comments</p>
    </figure>''',
}

CSS = '''
/* Draft additions use the existing Reading Room tokens and type. */
.slide .evidence{width:100%;text-align:left;margin:0;}
.slide .evidence h3{font-size:clamp(24px,2.3vw,31px);margin:0 0 24px;}
.slide .evidence table{width:100%;border-collapse:collapse;}
.slide .evidence th,.slide .evidence td{font-size:clamp(18px,1.55vw,22px);line-height:1.4;padding:16px 12px;border-top:1px solid var(--rule);}
.slide .evidence th{color:var(--green);font-weight:600;}
.slide .evidence thead th{font-family:var(--sans);text-transform:none;letter-spacing:0;border-top:0;}
.slide .evidence tbody tr:nth-child(even){background:transparent;}
.slide .evidence .evidence-note{font:17px/1.5 var(--sans);color:var(--muted);margin:20px 0 0;}
.slide .cooccurrence th,.slide .cooccurrence td{padding:18px 5px;text-align:center;font-size:18px;}
.slide .cooccurrence .present{background:var(--clay-bg);color:var(--green);}
.slide .crossover td:first-child{width:60%;}
.slide .crossover strong{color:var(--clay-ink);}
.slide .mixture .chart-lead{font-size:22px;margin-bottom:30px;}
.mixture-bar{display:flex;width:100%;height:90px;margin-bottom:22px;}
.mixture-bar .portion{display:flex;align-items:center;justify-content:center;font:600 32px/1 var(--serif);}
.mixture-bar .topic-a{background:var(--green);color:var(--paper);}
.mixture-bar .topic-b{background:var(--clay-bg);color:var(--clay-ink);}
.slide .evidence .mixture-key th{white-space:nowrap;}
.slide .interpretation .word-cluster{font:italic 30px/1.6 var(--serif);color:var(--green);margin:0 0 28px;}
.slide .topic-count th:first-child{width:72px;text-align:center;}
.slide .topic-count tbody th{font:600 34px/1 var(--serif);}
.slide .topic-count td{font-size:19px;line-height:1.45;padding:12px;}
.slide .topic-count .evidence-note{margin-top:14px;}
.word-group{display:block;white-space:normal;margin:2px 0;}
.slide .topic-count td{padding:8px 12px;}
.slide .model-output tbody th{width:72px;text-align:center;font:600 30px/1 var(--serif);}
.slide .model-output td{font-size:clamp(17px,1.45vw,21px);}
.slide .debate-comments h3{margin-bottom:14px;}
.slide .debate-comments td{padding:6px 10px;font-size:clamp(15px,1.2vw,18px);line-height:1.35;}
.slide .debate-comments .evidence-note{margin-top:10px;}
.slide .debate-comments td:last-child{width:56px;text-align:right;font:15px/1.4 var(--mono);color:var(--muted);}
.slide .debate-comments tr.group th{width:auto;text-align:left;font:600 17px/1.3 var(--sans);color:var(--clay-ink);padding:12px 10px 4px;}
.slide.split:not(.title)>.split-grid{align-items:start;}
.slide .col-img figure:not(.evidence) img{max-height:62vh;width:100%;object-fit:contain;}
.draft-nav-label{color:var(--clay-ink);opacity:1;}
/* chat-bubble reveal pair (slides 7-8): one large centered image, identical box on both slides */
.slide.reveal>figure{max-width:none;align-self:center;margin-top:4px;}
.slide.reveal figure img{max-height:66vh;max-width:100%;width:auto;}
.slide.reveal.fitted figure img{max-height:66vh;}
/* Borges diptych (last slide): standard columns (a wider image column shrank the text at 1280x720);
   the wide painting is centered vertically beside the text instead of hanging at the top */
.slide.split.wide-img:not(.title)>.split-grid{align-items:center;}
@media(max-width:1000px) and (min-width:761px){
 .slide.split>.split-grid{grid-template-columns:1fr 1fr;gap:4%;}
 .slide .evidence th,.slide .evidence td{padding:10px 5px;font-size:17px;}
 .slide .cooccurrence th,.slide .cooccurrence td{font-size:17px;padding:14px 2px;}
 .slide .evidence h3{margin-bottom:16px;}
 .slide .evidence .evidence-note{font-size:17px;}
 .slide .interpretation .word-cluster{font-size:25px;}
}
'''


_base_render = deck.render_blocks


def render_with_visuals(lines, lead=False):
    out, pending = [], []
    for line in lines:
        match = re.fullmatch(r'::: visual (\w+)', line.strip())
        if match:
            out.extend(_base_render(pending, lead=lead))
            pending = []
            out.append(('figure', VISUALS[match[1]]))
        else:
            pending.append(line)
    return out + _base_render(pending, lead=lead)


def embed_image(src):
    path = ROOT / src
    mime = 'image/png' if path.suffix.lower() == '.png' else 'image/jpeg'
    return 'data:' + mime + ';base64,' + base64.b64encode(path.read_bytes()).decode()


if __name__ == '__main__':
    deck.render_blocks = render_with_visuals
    deck._img_src = embed_image
    deck.OUT_DIR = str(HERE)
    deck.DECK_CSS += CSS
    source = HERE / 'ML7_Visual_Draft_2026-11-26.md'
    title, subtitle, meta, body = deck.parse_head(source.read_text().splitlines())
    output = Path(deck.build_deck('ML7_Visual_Draft_2026-11-26', title, subtitle, meta, body))
    text = output.read_text()
    text = text.replace('(slides) — WRIT 20833', '(Visual &amp; Clarity Draft · 2026-11-26) — WRIT 20833')
    nav = '<div class="deck-home"><span class="draft-nav-label">ML7 · Visual &amp; clarity draft</span><span class="sep">·</span><a href="../../docs/lectures/ml7.html">Course reading</a></div>'
    text = re.sub(r'<div class="deck-home">.*?</div>', lambda _: nav, text, count=1)
    source_notes = {
        1: 'Original course lecture: materials/lectures/ml7.md. The opening connects close and distant reading to the counting and sentiment work already taught.',
        4: 'Bag-of-words assumptions: Blei, Ng & Jordan, Latent Dirichlet Allocation (2003), pp. 994–996. https://www.jmlr.org/papers/volume3/blei03a/blei03a.pdf . The limit described here belongs to this LDA pipeline, not to every NLP method.',
        5: 'Illustration generated with the built-in image_gen tool, using the original ML7 paintings as style references. Asset: assets/ml7_duck_ambiguity.jpg (compressed from the generated PNG). Full prompt: image_prompts.json.',
        6: 'Document and corpus definitions: Blei, Ng & Jordan (2003), section 2. https://www.jmlr.org/papers/volume3/blei03a/blei03a.pdf . The four-document word-presence table is a constructed teaching example with shared win/lose vocabulary, not fitted model output.',
        7: 'Topic mixtures: Blei, Ng & Jordan (2003), section 3. https://www.jmlr.org/papers/volume3/blei03a/blei03a.pdf . Gensim LdaModel: https://radimrehurek.com/gensim/models/ldamodel.html . The 70/30 mixture illustrates proportions already used in the course lecture, not a fitted result.',
        8: 'Latent topics, Dirichlet-distributed mixtures, and word-topic assignments: Blei, Ng & Jordan (2003), section 3. https://www.jmlr.org/papers/volume3/blei03a/blei03a.pdf . The vocabulary is a constructed illustration from the original course lecture, not a fitted topic or an extract from The Great Gatsby.',
        9: 'The two labels are possible human interpretations of a constructed word list. They are not algorithm-generated labels or claims about a fitted corpus.',
        10: 'num_topics is the requested number of latent topics: Gensim LdaModel parameter documentation. https://radimrehurek.com/gensim/models/ldamodel.html . The 2/3/6 comparison shows schematic top-word lists using the same eight-word vocabulary, with win/lose permitted in multiple topics. It is not fitted LDA output or an exclusive partition of the vocabulary.',
        12: 'Original course illustration: materials/lectures/images/ml7_airplane_sq.jpg.',
        13: 'Constructed 15-comment and 11-comment examples: notebooks/codeAlongs/WRIT20833_Topic_Modeling_Gensim_2026.ipynb, Parts 1 and 3. Neither demonstration uses collected comments.',
        14: 'Both sample size and overlapping vocabulary affect the demonstration; it does not isolate their contributions. Illustration generated with the built-in image_gen tool. Asset: assets/ml7_tangled_topics.jpg (compressed from the generated PNG). Full prompt: image_prompts.json.',
        15: 'Gensim documents random_state as a seed or RandomState object used for reproducibility. https://radimrehurek.com/gensim/models/ldamodel.html . The accompanying course notebook explains random starting guesses and version-sensitive results.',
        17: 'Shared topic-word distributions: Blei, Ng & Jordan (2003), section 3. https://www.jmlr.org/papers/volume3/blei03a/blei03a.pdf . Map analogy: Jorge Luis Borges, On Exactitude in Science (also referenced in the original course lecture).',
    }
    # Keys above use the original 17-slide numbering. A crossover slide now follows slide 7,
    # and the debate demo (original 14) became three slides; map each note to its final slide.
    renumber = {8: 9, 9: 10, 10: 11, 12: 13, 13: 14, 14: 17, 15: 18, 17: 20}
    source_notes = {renumber.get(number, number): note for number, note in source_notes.items()}
    run_note = ('Actual output from notebooks/codeAlongs/WRIT20833_Topic_Modeling_Gensim_2026.ipynb, '
                'reproduced by drafts/ml7_visual_draft_2026-11-26/verify_topic_output.py '
                '(gensim 4.4.0, numpy 2.5.5, Python 3.12; num_topics=3, random_state=42, passes=10). '
                'Other gensim or numpy versions may return different topics; rerun before class in the course environment.')
    source_notes[14] = source_notes[14] + ' Toy corpus topics: ' + run_note
    source_notes[15] = ('Debate topics: ' + run_note + ' Ask students to name each topic before advancing. '
                        'Most will produce plausible labels; that plausibility is the point of the next slide.')
    source_notes[16] = ('Dominant-topic shares from get_document_topics on the same run. Topic 0 also holds '
                        '"Finally some common sense values in our schools" and "My kids should learn this at home, not at school." '
                        'Topic 2 also holds "God and country, that\'s what built this nation." Topic 1 holds "Whose religion gets to decide?" '
                        'and "Put the Constitution in classrooms, not commandments." Stance readings are ours, not the model\'s. '
                        'No lemmatizing: school/schools and classroom/classrooms count as different words. '
                        + run_note)
    source_notes[8] = 'Blei, Ng & Jordan (2003), section 3 and equation 6: word-topic assignment depends on the topic-word probabilities and the document topic mixture. https://www.jmlr.org/papers/volume3/blei03a/blei03a.pdf . The examples are constructed to illustrate shared vocabulary; they are not model predictions. A shared word does not by itself establish multiple subjects in a document. Short, otherwise uninformative documents may leave the model uncertain even if it returns a confident-looking mixture. Topic priors and the learned corpus patterns also affect that estimate.'
    # Two reveal slides (chat bubbles) now follow the co-occurrence slide (6): shift later notes by two.
    source_notes = {(number + 2 if number >= 7 else number): note for number, note in source_notes.items()}
    bubbles = ('Constructed teaching example, not collected comments. Image master: '
               'materials/lectures/images/ml7_chat_bubbles_{name}.png; embedded as '
               'assets/ml7_chat_bubbles_{name}.jpg (compressed, 1671x941 for both slides). '
               'Generated with the built-in image_gen tool; prompts in image_prompts.json. ')
    source_notes[7] = (bubbles.format(name='plain') +
                       'Ask: what subject do these three comments share? Let students answer before advancing; '
                       'no one has to be told it is about a sports team. Then ask whether the three agree: one '
                       'celebrates a win, one defends the coach after a loss, one only describes practice. '
                       'A shared topic does not require a shared opinion.')
    source_notes[8] = (bubbles.format(name='color_coded') +
                       'Green: coach, team, and game occur together in all three comments. That repeated '
                       'co-occurrence across documents is the kind of evidence a topic model works from. '
                       '"Coach" is a noun in the first two comments and a verb in the third ("They coach the team"); '
                       'our word-count preprocessing turns both into the same token, coach. '
                       'Gray: stopwords (the, our, but, they, before; all on the course stopword list), removed before modeling. '
                       'Orange: the content words that remain, each appearing in only one of these comments; '
                       'that is what the legend\'s "Low co-occurrence" means here. '
                       'The colors illustrate co-occurrence. They are not LDA topic probabilities, and no model was run. '
                       'And the three still disagree: a shared topic does not require a shared opinion.')
    source_notes[22] += (' Illustration: a diptych after Borges, a one-to-one map lying over the valley it represents '
                         '(left) beside a small traveler\'s map of the same valley that keeps only river, bridge, town, and route (right). '
                         'Generated with the built-in image_gen tool. Master: materials/lectures/images/ml7_borges_map_diptych.png; '
                         'embedded as assets/ml7_borges_map_diptych.jpg. Prompt: image_prompts.json.')
    # Tag the two chat-bubble slides so the reveal CSS can enlarge and center their image.
    text = re.sub(r'<section class="slide">(?=(?:(?!</section>).)*?alt="(?:Three|The same three) chat bubbles)',
                  '<section class="slide reveal">', text, flags=re.S)
    text = re.sub(r'<section class="slide split">(?=(?:(?!</section>).)*?alt="A painted diptych of one river valley)',
                  '<section class="slide split wide-img">', text, flags=re.S)
    slide_no = 0
    def add_notes(match):
        global slide_no
        slide_no += 1
        note = source_notes.get(slide_no)
        if slide_no == 1:
            note += ' Original title illustration: materials/lectures/images/ml7_title.jpg.'
        aside = f'<aside hidden class="speaker-notes">{html.escape(note)}</aside>' if note else ''
        return match[0].replace('</section>', aside + '</section>')
    text = re.sub(r'<section class="slide\b.*?</section>', add_notes, text, flags=re.S)
    output.write_text(text)
    print(output)
