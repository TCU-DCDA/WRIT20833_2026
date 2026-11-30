"""Native HTML visuals for lecture slides and reading pages, and the CSS they need.

A slide block (or a reading-page section) names one with a line `::: visual NAME`; build_lectures.py
renders it as a figure in place. Tables and charts stay real HTML: editable, searchable, readable by
screen readers, and exact (no baked-in text). Ported from the ML7 visual & clarity draft (2026-11-26),
published as ML7 on 2026-11-29. Every example here is labeled on the figure as constructed, illustrative,
or actual notebook output.

DECK_CSS is added only to decks that use a visual or a section class; READING_CSS only to reading pages
that use a visual, so lectures without them build exactly as before.
"""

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
    'threads': '''<figure class="evidence crossover threads">
      <h3>One film, several threads</h3>
      <table aria-label="Invented word clusters from a hypothetical collection of reviews of Up, each with a possible reader's label. Ellie, wife, opening, montage, cried: loss and grief. Russell, kid, father, scout, badge: family, chosen and missing. Pixar, Disney, studio, Toy Story, sequels: the studio before and after Disney.">
        <thead><tr><th scope="col">Words that travel together</th><th scope="col">A reader's label</th></tr></thead>
        <tbody>
          <tr><td>ellie · wife · opening · montage · cried</td><td>Loss and grief</td></tr>
          <tr><td>russell · kid · father · scout · badge</td><td>Family, chosen and missing</td></tr>
          <tr><td>pixar · disney · studio · toy story · sequels</td><td>The studio before and after Disney</td></tr>
        </tbody>
      </table>
      <p class="evidence-note">Invented word lists, not fitted results<br>The model groups the words; the history is what you bring.</p>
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

DECK_CSS = '''
/* Native lecture visuals (::: visual NAME) and per-section slide classes (<!-- class: NAME -->). */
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
.slide .topic-count .word-group{margin:0;}  /* the 6-topic row stacks 6 groups; their margins pushed the note into the nav at 1280x720 */
/* the figure is this slide's tallest column, so auto-fit (--fit) must shrink it too, not just the text
   column: on short laptop screens (1366x650, 1280x620) the fixed-px table overflowed by 60-80px */
.slide.fitted .topic-count h3{font-size:calc(clamp(24px,2.3vw,31px)*var(--fit,1));margin-bottom:calc(24px*var(--fit,1));}
.slide.fitted .topic-count thead th{font-size:calc(clamp(18px,1.55vw,22px)*var(--fit,1));padding:calc(16px*var(--fit,1)) 12px;}
.slide.fitted .topic-count tbody th{font-size:calc(34px*var(--fit,1));}
.slide.fitted .topic-count td{font-size:calc(19px*var(--fit,1));padding:calc(8px*var(--fit,1)) 12px;}
.slide.fitted .topic-count .evidence-note{font-size:max(12px,calc(17px*var(--fit,1)));margin-top:calc(14px*var(--fit,1));}
.slide .model-output tbody th{width:72px;text-align:center;font:600 30px/1 var(--serif);}
.slide .model-output td{font-size:clamp(17px,1.45vw,21px);}
.slide .debate-comments h3{margin-bottom:14px;}
.slide .debate-comments td{padding:6px 10px;font-size:clamp(15px,1.2vw,18px);line-height:1.35;}
.slide .debate-comments .evidence-note{margin-top:10px;}
.slide .debate-comments td:last-child{width:56px;text-align:right;font:15px/1.4 var(--mono);color:var(--muted);}
.slide .debate-comments tr.group th{width:auto;text-align:left;font:600 17px/1.3 var(--sans);color:var(--clay-ink);padding:12px 10px 4px;}
.slide.split:not(.title)>.split-grid{align-items:start;}
.slide .col-img figure:not(.evidence) img{max-height:62vh;width:100%;object-fit:contain;}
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

READING_CSS = '''
/* Lecture visuals on the reading page: same figures as the slides, sized for the text column. */
.reading .evidence{margin:28px 0;text-align:left;}
.reading .evidence h3{margin:0 0 14px;}
.reading .evidence table{width:100%;border-collapse:collapse;}
.reading .evidence th,.reading .evidence td{padding:10px 8px;border-top:1px solid var(--rule);line-height:1.45;}
.reading .evidence th{color:var(--green);font-weight:600;}
.reading .evidence thead th{border-top:0;}
.reading .evidence .evidence-note{font-size:14px;color:var(--muted);margin:12px 0 0;}
.reading .cooccurrence th,.reading .cooccurrence td{text-align:center;}
.reading .cooccurrence .present{background:var(--clay-bg);color:var(--green);}
.reading .crossover strong{color:var(--clay-ink);}
.reading .mixture-bar{display:flex;width:100%;height:64px;margin:10px 0 16px;}
.reading .mixture-bar .portion{display:flex;align-items:center;justify-content:center;font:600 24px/1 var(--serif);}
.reading .mixture-bar .topic-a{background:var(--green);color:var(--paper);}
.reading .mixture-bar .topic-b{background:var(--clay-bg);color:var(--clay-ink);}
.reading .interpretation .word-cluster{font:italic 22px/1.6 var(--serif);color:var(--green);margin:0 0 14px;}
.reading .word-group{display:block;margin:2px 0;}
.reading .topic-count tbody th,.reading .model-output tbody th{width:56px;text-align:center;}
.reading .debate-comments td:last-child{width:56px;text-align:right;font-family:var(--mono);color:var(--muted);}
.reading .debate-comments tr.group th{text-align:left;color:var(--clay-ink);padding-top:14px;}
'''
