"""Build lecture pages from materials/lectures/*.md — the mini-lectures.

Each mini-lecture renders into TWO self-consistent views from one markdown source:
  * a student-facing **reading page**  -> docs/lectures/<slug>.html        (async reference)
  * a **slide deck** for live delivery -> docs/lectures/<slug>.deck.html   (synchronous class)

Both use the shared "Reading Room" theme (site_theme.py). The reading page links the external
../styles.css; the deck is **fully self-contained** (inlines the theme via PAGE(css_href=None) so it
can be presented offline / from a downloaded file). The markdown stays the single source of truth, so
the two views can never drift. Rendered subset: headings, paragraphs, lists, blockquotes, images, rules.

Pages sit one level below docs/, so repo-relative image paths (materials/…) are rewritten to absolute
raw.githubusercontent URLs the published site can reach (resolves once the repo is public).

Slide-source extras (added 2026-11-29 for ML7; lectures without them build exactly as before):
  * '::: visual NAME' on its own line -> a native HTML table/chart from build/lecture_visuals.py
  * '::: notes' inside a slide block   -> the rest of the block is that slide's hidden speaker notes
  * '<!-- class: NAME -->' in a section -> NAME is added to each of that section's slides (CSS hooks)
  * a section written only as slide blocks shows the blocks' text on the reading page

Run from repo root:  python3 build_lectures.py
"""
import os as _os
_os.chdir(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))  # repo root: paths below are repo-relative
import re, html, os
from PIL import Image
from site_theme import PAGE, site_header, site_footer, write_stylesheet, assert_accessible
from build_chatbot import CHAT_API_URL  # the Code Guide pill appears only once its Worker is deployed
from release_dates import day_table  # a lecture's opening date, stamped for the site search
import lecture_visuals  # native tables/charts for '::: visual NAME' lines, and their CSS

REPO = "TCU-DCDA/WRIT20833_2026"
RAW = f"https://raw.githubusercontent.com/{REPO}/main/"
OUT_DIR = "docs/lectures"

# Registry — which mini-lectures have authored pages. (slug, source_md, ml, day)
# The dashboard (build_index.py) links these; lectures without an entry stay "soon" placeholders.
LECTURES = [
    ("ml0", "materials/lectures/ml0.md", "ML0", "Day 1"),
    ("ml1", "materials/lectures/ml1.md", "ML1", "Day 1"),
    ("ml3", "materials/lectures/ml3.md", "ML3", "Day 3"),
    ("ml5", "materials/lectures/ml5.md", "ML5", "Day 4"),
    ("ml4", "materials/lectures/ml4.md", "ML4", "Day 9"),
    ("ml6", "materials/lectures/ml6.md", "ML6", "Day 10"),
    ("ml7", "materials/lectures/ml7.md", "ML7", "Day 16"),
    ("ml9", "materials/lectures/ml9.md", "ML9", "Day 19"),
]


def _img_src(src):
    """Repo-relative image path -> absolute raw URL the /docs site can load; pass through http(s)."""
    if src.startswith(("http://", "https://")):
        return src
    return RAW + src.lstrip("./")


def _is_upright(src):
    """True for a local portrait or square image. The reading page sets these beside the text, not full width."""
    path = src.lstrip("./")
    if src.startswith(("http://", "https://")) or not os.path.exists(path):
        return False
    with Image.open(path) as im:
        w, h = im.size
    return h >= w * 0.95


def md_inline(t):
    """Minimal inline markdown -> HTML: escape, then links/bold/italic/code."""
    t = html.escape(t, quote=False)
    t = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', t)
    t = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'<em>\1</em>', t)
    t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
    return t


def parse_head(lines):
    """Pull the title (# ), subtitle (## ), and optional <!-- meta: … --> off the top.

    Returns (title, subtitle, meta, body_lines) — body is everything after the consumed head.
    """
    title = subtitle = meta = None
    consumed = -1
    for idx, ln in enumerate(lines):
        s = ln.strip()
        if not s:
            continue
        if title is None and s.startswith("# ") and not s.startswith("## "):
            title = s[2:].strip(); consumed = idx; continue
        if title is not None and subtitle is None and s.startswith("## "):
            subtitle = s[3:].strip(); consumed = idx; continue
        m = re.match(r'<!--\s*meta:\s*(.+?)\s*-->', s)
        if m and meta is None:
            meta = m.group(1).strip(); consumed = idx; continue
        break  # first real body line
    return title, subtitle, meta, lines[consumed + 1:]


_BLOCK_START = re.compile(r'^(#{2,3}\s|>\s|-\s|!\[|\[!\[|```|---\s*$)')


def render_blocks(lines, lead=False):
    """Render the markdown subset to a list of (kind, html) blocks — kind is 'figure' or 'text'.

    HTML comments (e.g. layout directives) are skipped. If lead, the first paragraph gets .lead.
    """
    out, i, n, lead_done = [], 0, len(lines), not lead
    while i < n:
        s = lines[i].strip()
        if not s or s.startswith("<!--"):                      # blank / comment / directive
            i += 1; continue
        mv = re.fullmatch(r"::: visual (\w+)", s)               # native HTML table/chart (lecture_visuals.py)
        if mv:
            out.append(("figure", lecture_visuals.VISUALS[mv.group(1)]))
            i += 1; continue
        m = (re.match(r'\[!\[([^\]]*)\]\(([^)]+)\)\]\(([^)]+)\)$', s)    # linked image -> figure
             or re.match(r'!\[([^\]]*)\]\(([^)]+)\)', s))                # standalone image -> figure
        if m:
            alt = html.escape(m.group(1))
            cap = f"<figcaption>{alt}</figcaption>" if alt else ""
            img = f'<img src="{_img_src(m.group(2))}" alt="{alt}">'
            if m.lastindex == 3:                               # PAGE() makes outside links open a new tab
                img = f'<a href="{html.escape(m.group(3))}">{img}</a>'
            cls = ' class="upright"' if _is_upright(m.group(2)) else ""
            out.append(("figure", f'<figure{cls}>{img}{cap}</figure>'))
            i += 1; continue
        if s.startswith("```"):                                 # fenced code block, shown verbatim
            i += 1; code_lines = []
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i]); i += 1
            i += 1
            body = html.escape("\n".join(code_lines), quote=False)
            out.append(("text", f'<pre class="codeblock"><code>{body}</code></pre>'))
            continue
        if s == "---":
            out.append(("text", "<hr>")); i += 1; continue
        if s.startswith("### "):
            out.append(("text", f"<h3>{md_inline(s[4:])}</h3>")); i += 1; continue
        if s.startswith("## "):
            out.append(("text", f"<h2>{md_inline(s[3:])}</h2>")); i += 1; continue
        if s.startswith("> "):                                 # blockquote (consecutive > lines)
            block = []
            while i < n and lines[i].strip().startswith(">"):
                block.append(lines[i].strip().lstrip(">").strip()); i += 1
            # A real quotation (an attribution line follows, or it opens on a quote mark) keeps the
            # quote rule; anything else set off with ">" — a claim, a stat, a code line — is a panel.
            j = i
            while j < n and not lines[j].strip():
                j += 1
            quoted = (j < n and lines[j].strip().startswith(("—", "--"))) or \
                     block[0].lstrip("*_").startswith(('"', "“"))
            cls = "" if quoted else ' class="panel"'
            # Lines run together into one paragraph (a bare ">" starts the next) before inline markup,
            # so **bold** or *italic* that wraps a line still pairs up; the author's breaks stay as <br>.
            paras, cur = [], []
            for b in block + [""]:
                if b:
                    cur.append(b)
                elif cur:
                    paras.append(cur); cur = []
            body = "".join(f"<p>{md_inline(chr(10).join(p)).replace(chr(10), '<br>')}</p>" for p in paras)
            out.append(("text", f"<blockquote{cls}>{body}</blockquote>"))
            continue
        if s.startswith("- "):                                 # unordered list (items may wrap)
            items = []
            while i < n:
                st = lines[i].strip()
                if st.startswith("- "):                         # new item
                    items.append(st[2:]); i += 1
                elif items and st and not st.startswith("<!--") and not _BLOCK_START.match(st):
                    items[-1] += " " + st; i += 1               # wrapped continuation of current item
                else:
                    break                                       # blank / comment / next block ends the list
            out.append(("text", "<ul>" + "".join(f"<li>{md_inline(it)}</li>" for it in items) + "</ul>"))
            continue
        para = [s]; i += 1                                      # paragraph (until blank/comment/next block)
        while i < n and lines[i].strip() and not lines[i].strip().startswith("<!--") \
                and not _BLOCK_START.match(lines[i].strip()):
            para.append(lines[i].strip()); i += 1
        cls = ' class="lead"' if not lead_done else ""
        lead_done = True
        out.append(("text", f"<p{cls}>{md_inline(' '.join(para))}</p>"))
    return out


def render_body(lines, lead=False):
    """Flatten render_blocks into one HTML string (normal stacked flow — the reading page)."""
    return "\n".join(h for _, h in render_blocks(lines, lead=lead))


# ---------- reading page ----------

def build_reading(slug, title, subtitle, kicker, body, day=None):
    extra_css = lecture_visuals.READING_CSS if _uses_visuals(body) else ""
    body = reading_lines(body)
    masthead = (
        '<div class="backlink" data-pagefind-ignore="all"><a href="../index.html#lectures">← All lectures</a>'
        f'<span class="sep">·</span><a href="{slug}.deck.html">Slides ▸</a></div>'
        '<header class="masthead">'
        f'<div class="kicker">{html.escape(kicker)}</div>'
        f"<h1>{md_inline(title)}</h1>"
        + (f'<p class="sub">{md_inline(subtitle)}</p>' if subtitle else "")
        + "</header>"
    )
    # The home page's card for this lecture opens on its schedule day; the site search reads the same
    # date from this meta and hides the page from results until then (see build_search.py).
    opens = f' data-pagefind-meta="opens:{day_table()[int(day.split()[-1])][0].isoformat()}"' if day else ""
    inner = f'<div class="reading"{opens}>{masthead}{render_body(body, lead=True)}</div>'
    page = PAGE(html.escape(f"{title} — WRIT 20833"), inner, extra_css=extra_css, wrap=True, css_href="../styles.css",
                header=site_header(active="Lectures", prefix="../", chat=bool(CHAT_API_URL)),
                footer=site_footer("WRIT 20833 · When Coding Meets Culture · mini-lecture"))
    out = os.path.join(OUT_DIR, f"{slug}.html")
    open(out, "w", encoding="utf-8").write(page)
    return out


# ---------- slide deck (self-contained) ----------

DECK_CSS = r"""
.deck{position:fixed;inset:0;background:var(--paper);overflow:hidden;}
.slide{position:absolute;inset:0;display:none;flex-direction:column;justify-content:flex-start;
  padding:7vh 8vw 9vh;overflow:auto;}
.slide.active{display:flex;}
/* auto-fit: --fit scales a slide's type/figure to the screen it lands on */
.slide.fitted h1{font-size:calc(clamp(30px,5.4vw,56px)*var(--fit,1));}
.slide.fitted h2{font-size:calc(clamp(24px,4vw,42px)*var(--fit,1));}
.slide.fitted p,.slide.fitted li{font-size:calc(clamp(16px,2.05vw,24px)*var(--fit,1));}
.slide.fitted blockquote p{font-size:calc(clamp(19px,2.9vw,31px)*var(--fit,1));}
.slide.fitted figure img{max-height:calc(62vh*var(--fit,1));max-width:calc(100%*var(--fit,1));} .slide.title{justify-content:center;}
.slide>*{max-width:62rem;width:100%;}
.slide .kicker{font:600 13px/1 var(--mono);letter-spacing:.22em;text-transform:uppercase;
  color:var(--clay);margin-bottom:18px;}
.slide.title h1{font-family:var(--serif);color:var(--green);font-size:clamp(30px,5.4vw,56px);
  line-height:1.08;margin:0 0 16px;}
.slide.title .sub{font-family:var(--serif);font-style:italic;font-size:clamp(18px,2.7vw,27px);
  color:#464b3d;margin:0 0 20px;}
.slide h2{font-family:var(--serif);color:var(--paper);background:var(--green);
  font-size:clamp(24px,4vw,42px);line-height:1.12;
  margin:-7vh -8vw 4.5vh;padding:3.2vh 8vw;width:auto;max-width:none;
  display:flex;justify-content:space-between;align-items:center;gap:32px;}
/* slide-number pill — filled in by the script, so inserting a slide never means renumbering */
.slide h2 .num{flex-shrink:0;font:700 clamp(13px,1.3vw,18px)/1 var(--mono);color:var(--ink);
  background:var(--clay-bg);padding:.55em 1.1em;border-radius:999px;}
/* takeaway: a slide's closing paragraph, set wholly in italics, becomes a callout box */
.slide p.callout{background:var(--clay-bg);border:2px solid var(--green);border-radius:14px;
  padding:2.2vh 2vw;margin-top:10px;font-family:var(--serif);color:var(--ink);}
.slide p.callout em{font-style:normal;}
.slide pre.codeblock{font-size:clamp(15px,1.6vw,21px);}
.slide.title .kicker{width:fit-content;background:var(--clay-bg);color:var(--clay-ink);
  padding:10px 18px;border-radius:999px;margin-bottom:26px;}
.slide .dots{display:flex;gap:10px;margin:2px 0 22px;}
.slide .dots i{width:11px;height:11px;border-radius:999px;background:var(--clay);}
.slide .dots i:first-child{width:40px;background:var(--green);}
.slide .dots i:last-child{background:var(--green-mid);}
/* title slides: the h1/.sub rules above outrank the generic .fitted ones, so auto-fit never shrank
   them and a title split overflowed short screens (ML7 slide 1: 10-22px at 1280x720-1280x620) */
.slide.title.fitted h1{font-size:calc(clamp(30px,5.4vw,56px)*var(--fit,1));}
.slide.title.fitted .sub{font-size:calc(clamp(18px,2.7vw,27px)*var(--fit,1));margin-bottom:calc(20px*var(--fit,1));}
.slide.title.fitted .kicker{margin-bottom:calc(26px*var(--fit,1));}
.slide.title.fitted .dots{margin-bottom:calc(22px*var(--fit,1));}
.slide p{font-size:clamp(16px,2.05vw,24px);line-height:1.5;margin:0 0 16px;color:var(--ink);}
.slide p.lead{font-family:var(--serif);color:#3c4133;}
.slide ul{font-size:clamp(16px,2vw,23px);line-height:1.45;margin:0 0 16px;padding-left:1.1em;}
.slide li{margin:10px 0;}
.slide blockquote{margin:10px 0 18px;padding:6px 0 6px 22px;border-left:4px solid var(--clay);
  font-family:var(--serif);font-style:italic;color:#474c3d;}
.slide blockquote p{font-size:clamp(19px,2.9vw,31px);line-height:1.38;margin:0;}
/* not a quotation — set off as a theme card: even 1px border + drop shadow, no left rule */
.slide blockquote.panel{padding:2.2vh 2vw;background:var(--surface);border:1px solid var(--rule);
  border-radius:3px;box-shadow:0 1px 3px rgba(0,0,0,.06);font-style:normal;color:var(--ink);}
/* a "### " line on a slide is a punchline, not a sub-label */
.slide h3{font-family:var(--serif);color:var(--green);font-size:clamp(22px,3.1vw,34px);
  line-height:1.22;margin:6px 0 18px;}
.slide.fitted h3{font-size:calc(clamp(22px,3.1vw,34px)*var(--fit,1));}
.slide figure{margin:6px 0;text-align:center;min-height:0;flex:0 1 auto;}

.slide figure img{max-height:62vh;width:auto;max-width:100%;border:1px solid var(--rule);
  border-radius:3px;background:var(--surface);padding:6px;}
.slide figcaption{font:12px/1.5 var(--mono);color:var(--muted);margin-top:8px;}
/* two-column split slide (text | image) */
.slide.split>.split-grid{display:grid;grid-template-columns:1.04fr .96fr;gap:5%;align-items:center;
  max-width:76rem;width:100%;}
.slide.split .col-text>*:first-child{margin-top:0;}
.slide.split:not(.title)>.split-grid{align-items:start;}   /* text starts level with the image top */
.slide.split .col-img figure{margin:0;}
.slide.split .col-img figure img{max-height:72vh;}
@media (max-width:760px){.slide.split>.split-grid{grid-template-columns:1fr;gap:20px;}}
/* two text columns ('::: col' in a slide block): a lineated statement | the takeaways */
.slide .cols{display:grid;grid-template-columns:1fr 1fr;gap:5%;align-items:start;max-width:76rem;width:100%;}
.slide .cols .col-b>*:first-child{margin-top:0;}
.slide p.lineated{font-family:var(--serif);font-size:clamp(20px,3vw,34px);line-height:1.4;}
@media (max-width:760px){.slide .cols{grid-template-columns:1fr;gap:20px;}}
/* gallery slide — text on top, figures in a row underneath */
.slide.gallery .fig-row{display:grid;gap:4%;align-items:start;max-width:74rem;width:100%;margin-top:6px;}
.slide.gallery .fig-row.cols-2{grid-template-columns:1fr 1fr;}
.slide.gallery .fig-row.cols-3{grid-template-columns:repeat(3,1fr);}
.slide.gallery .fig-row.cols-4{grid-template-columns:repeat(2,1fr);}
.slide.gallery .fig-row figure{margin:0;}
.slide.gallery .fig-row figure img{max-height:42vh;width:100%;object-fit:contain;background:#fbfaf6;}
.slide.gallery .fig-row figcaption{font-size:12px;}
@media (max-width:760px){.slide.gallery .fig-row{grid-template-columns:1fr !important;gap:16px;}}
.deck-progress{position:fixed;left:0;bottom:0;height:4px;background:var(--green);width:0;
  transition:width .2s;z-index:10;}
.deck-hint{position:fixed;left:16px;bottom:11px;font:600 12px/1 var(--mono);letter-spacing:.1em;
  text-transform:uppercase;color:var(--faint);z-index:10;}
.deck-home{position:fixed;right:16px;bottom:11px;z-index:10;display:flex;gap:11px;align-items:baseline;
  font:600 12px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;opacity:.5;transition:opacity .2s;}
.deck-home:hover{opacity:1;}
.deck-home a{color:var(--green-mid);border:none;text-decoration:none;}
.deck-home a:hover{color:var(--clay);}
.deck-home .sep{color:var(--faint);}
@media print{.deck{position:static;overflow:visible;}
  .slide{display:flex !important;position:relative;inset:auto;min-height:88vh;page-break-after:always;
    border-bottom:1px solid var(--rule);}
  .deck-progress,.deck-hint,.deck-home{display:none;}}
"""

DECK_SCRIPT = """
<script>
(function(){
  var s=[].slice.call(document.querySelectorAll('.slide'));
  var prog=document.querySelector('.deck-progress'), i=0;
  s.forEach(function(el,k){var h=el.querySelector('h2'); if(!h)return;
    var n=document.createElement('span'); n.className='num'; n.textContent=String(k+1).padStart(2,'0');
    n.setAttribute('aria-label','slide '+(k+1)+' of '+s.length); h.appendChild(n);});
  function show(n){i=Math.max(0,Math.min(s.length-1,n));
    s.forEach(function(el,k){el.classList.toggle('active',k===i);el.scrollTop=0;});
    if(prog)prog.style.width=((i+1)/s.length*100)+'%';
    if(history.replaceState)history.replaceState(null,'','#'+(i+1));}
  document.addEventListener('keydown',function(e){
    if(['ArrowRight','ArrowDown','PageDown',' '].indexOf(e.key)>-1){e.preventDefault();show(i+1);}
    else if(['ArrowLeft','ArrowUp','PageUp'].indexOf(e.key)>-1){e.preventDefault();show(i-1);}
    else if(e.key==='Home'){show(0);} else if(e.key==='End'){show(s.length-1);}});
  document.addEventListener('click',function(e){if(!e.target.closest('a'))show(i+1);});
  // ---- auto-fit -------------------------------------------------------
  // A room projector may be 1024x768 or 1920x1080; we can't know. Scale each
  // slide's type down just enough to fit — but never below FLOOR, because a
  // slide nobody can read from the back row is worse than one that scrolls.
  var FLOOR = 0.72;                       // 72% of authored size, empirically legible
  function fit(el){
    el.style.removeProperty('--fit');
    var prev = el.style.display; if(!el.classList.contains('active')) el.style.display='flex';
    var avail = el.clientHeight
              - parseFloat(getComputedStyle(el).paddingTop)
              - parseFloat(getComputedStyle(el).paddingBottom);
    var need = 0;
    [].slice.call(el.children).forEach(function(c){
      var r=c.getBoundingClientRect(), m=getComputedStyle(c);
      need += r.height + (parseFloat(m.marginTop)||0) + (parseFloat(m.marginBottom)||0);
    });
    if(need > avail*0.99 && need > 0){
      // aim 2% under: a width-constrained figure doesn't shrink with --fit alone
      var k = Math.max(FLOOR, (avail*0.98)/need);
      el.style.setProperty('--fit', k.toFixed(3));
      el.classList.add('fitted');
      if((avail*0.98)/need < FLOOR) el.setAttribute('data-overfull','');
    } else { el.classList.remove('fitted'); el.removeAttribute('data-overfull'); }
    if(!el.classList.contains('active')) el.style.display = prev;
  }
  // two passes: the first can leave a few px when a figure is the tall child
  function fitAll(){ s.forEach(fit); s.forEach(fit); }
  var t; addEventListener('resize', function(){ clearTimeout(t); t=setTimeout(fitAll,120); });
  if(document.fonts && document.fonts.ready) document.fonts.ready.then(fitAll);
  [].slice.call(document.images).forEach(function(im){
    if(!im.complete) im.addEventListener('load', fitAll);
  });
  addEventListener('load', fitAll);
  fitAll();
  var h=parseInt((location.hash||'').slice(1),10); show(h?h-1:0);
})();
</script>
"""


# ---------- deck distillation ----------
# A lecture section may carry a deck-only condensation:
#
#     <!-- slide:
#     Fluency used to be **expensive** — so polish was a fair proxy for thought.
#     - Language models broke that correlation
#     - **Truthiness** — feels true before the evidence arrives
#     -->
#
# The DECK renders that instead of the section's prose; the READING PAGE renders the
# prose and never shows the block. Sections without one fall back to the old behavior
# (the whole section on the slide). Figures always come from the section itself, so
# images and the layout directives keep working untouched.

def pop_slide_blocks(lines):
    """Return (list_of_slide_blocks, lines_without_them).

    A section may carry SEVERAL blocks — each becomes its own deck slide under the
    same heading, so one prose section can pace out over as many screens as it needs.
    """
    out, blocks, cur, i, n = [], [], None, 0, len(lines)
    while i < n:
        st = lines[i].strip()
        if cur is None and re.match(r"^<!--\s*slide:\s*$", st):
            cur, i = [], i + 1
            while i < n and lines[i].strip() != "-->":
                cur.append(lines[i]); i += 1
            blocks.append(cur); cur = None; i += 1
            continue
        out.append(lines[i]); i += 1
    return blocks, out


def pop_slide_block(lines):
    """First block only (used for the title/lead slide)."""
    blocks, rest = pop_slide_blocks(lines)
    return (blocks[0] if blocks else None), rest


def strip_slide_blocks(lines):
    """Reading-page path: drop deck-only blocks entirely."""
    return pop_slide_blocks(lines)[1]


# Speaker notes: inside a slide block, a '::: notes' line starts the presenter's notes for that slide.
# They go into the deck as a hidden <aside class="speaker-notes"> and never reach the reading page.
def split_notes(block):
    """A slide block -> (content_lines, notes_text or '')."""
    cut = next((n for n, ln in enumerate(block) if ln.strip() == "::: notes"), None)
    if cut is None:
        return block, ""
    return block[:cut], " ".join(ln.strip() for ln in block[cut + 1:] if ln.strip())


def _section_classes(lines):
    """'<!-- class: reveal -->' in a section adds 'reveal' to the class of each of its slides."""
    return " ".join(m.group(1) for ln in lines
                    for m in [re.search(r"<!--\s*class:\s*([\w -]+?)\s*-->", ln)] if m)


def _decorate(section_html, classes="", notes=""):
    """Add section classes and a speaker-notes aside to one rendered <section>."""
    if classes:
        section_html = section_html.replace('<section class="slide', f'<section class="slide {classes}', 1)
    if notes:
        section_html = section_html.replace(
            "</section>", f'<aside hidden class="speaker-notes">{html.escape(notes)}</aside></section>', 1)
    return section_html


def reading_lines(body):
    """Reading-page path. A section with prose shows its prose (slide blocks dropped, as before). A section
    written only as slide blocks (no prose besides images and directives) shows the blocks' text instead,
    notes removed, so a slides-first lecture still gets a full reading page."""
    segs, cur = [], []
    for ln in body:
        if ln.strip().startswith("## ") and cur:
            segs.append(cur); cur = []
        cur.append(ln)
    segs.append(cur)
    out = []
    for seg in segs:
        blocks, rest = pop_slide_blocks(seg)
        prose = [ln for ln in rest if ln.strip() and not ln.strip().startswith(("<!--", "## ", "![", "[!["))]
        if blocks and not prose:
            head = [ln for ln in rest[:1] if ln.strip().startswith("## ")]
            tail = rest[len(head):]
            seg_out = list(head)
            for b in blocks:
                seg_out += [""] + split_notes(b)[0] + [""]
            out += seg_out + tail
        else:
            out += rest
    return out


def _uses_visuals(body):
    return any(re.fullmatch(r"::: visual \w+", ln.strip()) for ln in body)


def _uses_slide_extras(body):
    return _uses_visuals(body) or any(re.search(r"<!--\s*class:", ln) for ln in body)


def split_slides(body_lines):
    """Split body into (heading_or_None, content_lines) segments at each '## ' boundary.

    The first segment (before any ## ) is the lead — it rides on the title slide.
    """
    slides, head, cur = [], None, []
    for ln in body_lines:
        if ln.strip().startswith("## "):
            slides.append((head, cur)); head, cur = ln.strip()[3:].strip(), []
        else:
            cur.append(ln)
    slides.append((head, cur))
    return slides


_CALLOUT = re.compile(r'^<p><em>((?:(?!</?em>).)*)</em></p>$', re.S)   # closing takeaway line -> callout


def _render_one_slide(head, blocks, split, gallery, cont=False):
    """Render a single <section> from already-rendered blocks.

    Figure captions are dropped on slides — they are long descriptive alt text,
    written for the reading page. The <img alt=...> keeps them for screen readers.
    """
    blocks = [(k, (re.sub(r"<figcaption>.*?</figcaption>", "", h, flags=re.S)
                   if k == "figure" else h)) for k, h in blocks]
    texts = [n for n, (k, _) in enumerate(blocks) if k != "figure"]
    if texts:  # only the slide's closing line can be the takeaway
        k, h = blocks[texts[-1]]
        blocks[texts[-1]] = (k, _CALLOUT.sub(r'<p class="callout">\1</p>', h))
    figs = [h for k, h in blocks if k == "figure"]
    h2 = f"<h2>{md_inline(head)}</h2>" if head else ""
    if cont:  # continuation of the same heading — keep it, mark it quietly
        h2 = f'<h2 class="cont">{md_inline(head)}</h2>' if head else ""
    if gallery and figs:
        text = "\n".join(h for k, h in blocks if k != "figure")
        figrow = f'<div class="fig-row cols-{min(len(figs), 4)}">' + "".join(figs) + "</div>"
        return f'<section class="slide gallery">{h2}{text}{figrow}</section>'
    if split and figs:
        text = "\n".join(h for k, h in blocks if k != "figure")
        inner = (f'{h2}<div class="split-grid"><div class="col-text">{text}</div>'
                 f'<div class="col-img">{"".join(figs)}</div></div>')
        return f'<section class="slide split">{inner}</section>'
    body_html = "\n".join(h for _, h in blocks)
    return f'<section class="slide">{h2}{body_html}</section>'


def _columns(lines):
    """A slide block split by a '::: col' line -> two text columns, or None if there is no split.

    The marker is not an HTML comment because it sits inside the slide comment, and its '-->' would close it.

    The left column is lineated: each source line keeps its own line, set large in the serif;
    a blank line between lines leaves a stanza break.
    The right column renders as usual, and its closing all-italic line still becomes the callout.
    """
    cut = next((n for n, ln in enumerate(lines) if ln.strip() == "::: col"), None)
    if cut is None:
        return None
    head = [ln.strip() for ln in lines[:cut]]
    while head and not head[0]: head.pop(0)
    while head and not head[-1]: head.pop()
    left = "<br>".join(md_inline(ln) for ln in head)   # a blank line stays as a stanza break
    right = render_blocks(lines[cut + 1:])
    if right:
        k, h = right[-1]
        right[-1] = (k, _CALLOUT.sub(r'<p class="callout">\1</p>', h))
    return [("text", f'<div class="cols"><div class="col-a"><p class="lineated">{left}</p></div>'
                     f'<div class="col-b">{"".join(h for _, h in right)}</div></div>')]


def _content_slide(head, lines):
    """One deck content slide.

    Layout directives (HTML comments anywhere in the segment):
      * '<!-- layout: split -->'   -> text | image, two columns
      * '<!-- layout: gallery -->' -> text on top, the figures in a row of equal columns underneath
    """
    split = any("<!-- layout: split -->" in ln for ln in lines)
    gallery = any("<!-- layout: gallery -->" in ln for ln in lines)
    classes = _section_classes(lines)
    slide_blocks, prose_lines = pop_slide_blocks(lines)
    notes = []
    if slide_blocks:
        pairs = [split_notes(b) for b in slide_blocks]
        slide_blocks, notes = [c for c, _ in pairs], [t for _, t in pairs]
    if slide_blocks:
        # deck-only condensation supplies the text; figures still come from the section.
        # Several blocks -> several slides; the figures ride on the LAST one.
        figs_only = [h for k, h in render_blocks(prose_lines) if k == "figure"]
        rendered = [_columns(sl) or render_blocks(sl) for sl in slide_blocks]
        # A block may carry its own image (repeat the ![]() inside it). If none does,
        # the section's figures ride on the FIRST slide — where the opening beat is.
        owns_fig = [any(k == "figure" for k, _ in r) for r in rendered]
        host = owns_fig.index(True) if any(owns_fig) else 0
        out = []
        for n_, bl in enumerate(rendered):
            if not any(owns_fig) and n_ == host:
                bl = bl + [("figure", h) for h in figs_only]
            has_fig = any(k == "figure" for k, _ in bl)
            out.append(_decorate(_render_one_slide(head, bl, split and has_fig, gallery and has_fig,
                                                   cont=(n_ > 0)), classes, notes[n_]))
        return "".join(out)
    blocks = render_blocks(lines)
    figs = [h for k, h in blocks if k == "figure"]
    if gallery and figs:
        text = "\n".join(h for k, h in blocks if k != "figure")
        figrow = f'<div class="fig-row cols-{min(len(figs), 4)}">' + "".join(figs) + "</div>"
        return f'<section class="slide gallery"><h2>{md_inline(head)}</h2>{text}{figrow}</section>'
    if split and figs:
        text = "\n".join(h for k, h in blocks if k != "figure")
        inner = (f"<h2>{md_inline(head)}</h2>"
                 f'<div class="split-grid"><div class="col-text">{text}</div>'
                 f'<div class="col-img">{"".join(figs)}</div></div>')
        return f'<section class="slide split">{inner}</section>'
    body_html = "\n".join(h for _, h in blocks)
    return f'<section class="slide"><h2>{md_inline(head)}</h2>{body_html}</section>'


def build_deck(slug, title, subtitle, kicker, body):
    segs = split_slides(body)
    block, lead_rest = pop_slide_block(segs[0][1])
    lead_notes = ""
    if block:
        block, lead_notes = split_notes(block)
    lead_split = any("<!-- layout: split -->" in ln for ln in segs[0][1])
    lead_blocks = render_blocks(block or segs[0][1], lead=True)
    if block and not any(k == "figure" for k, _ in lead_blocks):
        # as on content slides, the condensation supplies the text and the figures come from the section
        lead_blocks += [(k, h) for k, h in render_blocks(lead_rest) if k == "figure"]
    lead_figs = [re.sub(r"<figcaption>.*?</figcaption>", "", h, flags=re.S)
                 for k, h in lead_blocks if k == "figure"]
    title_head = (
        f'<div class="kicker">{html.escape(kicker)}</div>'
        f"<h1>{md_inline(title)}</h1>"
        + (f'<p class="sub">{md_inline(subtitle)}</p>' if subtitle else "")
        + '<div class="dots" aria-hidden="true"><i></i><i></i><i></i></div>'
    )
    if lead_split and lead_figs:
        lead_text = "\n".join(h for k, h in lead_blocks if k != "figure")
        title_slide = (
            '<section class="slide title split">'
            f'<div class="split-grid"><div class="col-text">{title_head}{lead_text}</div>'
            f'<div class="col-img">{"".join(lead_figs)}</div></div>'
            "</section>"
        )
    else:
        title_slide = (
            '<section class="slide title">'
            + title_head
            + "\n".join(h for _, h in lead_blocks)
            + "</section>"
        )
    title_slide = _decorate(title_slide, notes=lead_notes)
    content = "".join(_content_slide(head, lines) for head, lines in segs[1:] if head)
    nav = (f'<div class="deck-home"><a href="../index.html#lectures">↤ Lectures</a>'
           f'<span class="sep">·</span><a href="{slug}.html">Full text</a></div>'
           '<div class="deck-progress"></div>'
           '<div class="deck-hint">← → navigate · click to advance</div>')
    body_html = f'<div class="deck">{title_slide}{content}</div>{nav}{DECK_SCRIPT}'
    extra_css = DECK_CSS + (lecture_visuals.DECK_CSS if _uses_slide_extras(body) else "")
    page = PAGE(html.escape(f"{title} (slides) — WRIT 20833"), body_html,
                extra_css=extra_css, wrap=False, css_href=None,
                searchable=False)  # same text as the reading page, which search finds instead
    out = os.path.join(OUT_DIR, f"{slug}.deck.html")
    open(out, "w", encoding="utf-8").write(page)
    return out


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    assert_accessible(DECK_CSS)  # guard the deck's inlined CSS too (font floor + contrast)
    assert_accessible(lecture_visuals.DECK_CSS)
    assert_accessible(lecture_visuals.READING_CSS)
    write_stylesheet("docs")  # ensure the shared stylesheet exists for standalone runs
    for slug, src, ml, day in LECTURES:
        title, subtitle, meta, body = parse_head(open(src, encoding="utf-8").read().splitlines())
        kicker = meta or f"{ml} · {day}"
        r = build_reading(slug, title, subtitle, kicker, body, day)
        d = build_deck(slug, title, subtitle, kicker, body)
        print(f"wrote {r} ({os.path.getsize(r)} b) + {d} ({os.path.getsize(d)} b)")
