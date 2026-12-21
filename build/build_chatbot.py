"""Build the Code Guide chat page (docs/chatbot.html + docs/chatbot.js) — the after-hours tutor.

Only the chat WINDOW lives here, in the public course repo. The tutor's instructions, the per-assignment
context, and the Cloudflare Worker that calls the model live in the private `TCU-DCDA/WRIT20833-chatbot`
repo: publishing the rules would publish the recipe for talking the tutor out of them.

Sources: `build/chatbot/chatbot.js` (the page script), `build/chatbot/render.js` (reply rendering; unit tests in
`build/chatbot/render.test.js`) + this file (markup and page CSS, in the site theme).
Set CHAT_API_URL once the Worker is deployed; until then the page builds but build_index.py does not
link it, so students can't land on a chat window with nothing behind it.

Run from repo root:  python3 build/build_chatbot.py
"""
import os as _os
_os.chdir(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))  # repo root: paths below are repo-relative
import html
import os
from site_theme import PAGE, site_header, site_footer, write_stylesheet, assert_accessible

OUT = "docs/chatbot.html"
JS_SRC = "build/chatbot/chatbot.js"
JS_OUT = "docs/chatbot.js"
RENDER_SRC = "build/chatbot/render.js"   # reply rendering, no DOM: unit-tested with `node --test build/chatbot/render.test.js`
RENDER_OUT = "docs/render.js"

# The deployed Worker's chat endpoint, e.g. "https://writ20833-codeguide.<subdomain>.workers.dev/api/chat".
# Empty = not deployed yet: the page is built but not linked from the home page.
# Mothballed after Fall 2026 (chatbot repo MOTHBALL.md). Revive: set it back to the redeployed Worker's /api/chat URL.
CHAT_API_URL = ""


ASSIGNMENTS = [
    ("hw1", "Homework 1 — Comparisons, Conditionals, Lists & Loops"),
    ("hw2", "Homework 2 — Term Frequency"),
    ("hw3", "Homework 3 — Sentiment Analysis"),
    ("hw4", "Homework 4 — Topic Modeling & Integration"),
    ("capstone", "Capstone — Data-Driven Opinion"),
    ("sleuthing", "In-class lab — Code Sleuthing"),
]

CHAT_CSS = """
.chat{display:flex;flex-direction:column;background:var(--surface);
  /* fill the screen below the sticky site header (~57px); scroll-margin lands it just under that header */
  height:max(480px,calc(100vh - 80px));height:max(480px,calc(100dvh - 80px));scroll-margin-top:68px;
  /* drag the bottom-right corner to resize (height only: the side notes sit to its right); chatbot.js remembers it */
  resize:vertical;overflow:hidden;min-height:360px;
  border:1px solid var(--rule);border-top:2.5px solid var(--green);}
.chat-bar{display:flex;flex-wrap:wrap;align-items:center;gap:10px;padding:12px 16px;
  border-bottom:1px solid var(--rule);}
.chat-bar label{font:600 12px/1 var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--muted);}
#lesson-select{flex:1;min-width:200px;padding:7px 10px;font:15px var(--sans);color:var(--ink);
  background:var(--paper);border:1px solid var(--rule);}
.chat-tools{display:flex;gap:8px;margin-left:auto;}
.chat-tools button{padding:6px 12px;font:600 13px var(--sans);color:var(--green-link);cursor:pointer;
  background:transparent;border:1px solid var(--rule);}
.chat-tools button:hover{border-color:var(--green-link);}
.messages{flex:1;overflow-y:auto;padding:18px;display:flex;flex-direction:column;gap:12px;}
.message{display:flex;}
.message.user{justify-content:flex-end;}
.message-content{max-width:84%;padding:11px 15px;font-size:15px;line-height:1.6;color:var(--ink);
  background:var(--paper);border:1px solid var(--rule);}
.message.user .message-content{background:#e3ebe2;border-color:#bccdbd;}
.message.error .message-content{background:var(--clay-bg);border-color:var(--clay);color:var(--clay-ink);}
.message-content p{margin:0 0 9px;}
.message-content p:last-child,.message-content ul:last-child,.message-content ol:last-child{margin-bottom:0;}
.message-content h2,.message-content h3,.message-content h4{font-family:var(--serif);font-size:17px;margin:12px 0 6px;}
.message-content ul,.message-content ol{margin:0 0 9px;padding-left:20px;}
.message-content code{font:13.5px var(--mono);background:#e9e6da;padding:1px 5px;}
.message-content blockquote{margin:0 0 9px;padding:8px 12px;border-left:3px solid var(--green-mid);
  background:var(--surface);}
.callout{margin:0 0 9px;padding:8px 12px;border:1px solid var(--rule);border-radius:3px;
  background:var(--surface);box-shadow:0 1px 3px rgba(0,0,0,.06);}
.callout-tip{background:var(--clay-bg);}
.code-block{position:relative;margin:0 0 10px;}
.code-block pre{margin:0;padding:26px 14px 12px;overflow-x:auto;background:#262a20;}
.code-block code{font:13.5px/1.55 var(--mono);color:#eeeadc;background:none;padding:0;}
.code-lang{position:absolute;top:6px;left:12px;font:600 12px var(--mono);color:#c9c5b6;text-transform:uppercase;}
.copy-btn{position:absolute;top:4px;right:6px;padding:2px 8px;font:600 12px var(--sans);cursor:pointer;
  color:#eeeadc;background:transparent;border:1px solid #6f7466;}
.typing-indicator span{display:inline-block;width:7px;height:7px;margin-right:4px;border-radius:50%;
  background:var(--muted);animation:blink 1.2s infinite both;}
.typing-indicator span:nth-child(2){animation-delay:.2s;}
.typing-indicator span:nth-child(3){animation-delay:.4s;}
@keyframes blink{0%,80%,100%{opacity:.25;}40%{opacity:1;}}
@media (prefers-reduced-motion:reduce){.typing-indicator span{animation:none;opacity:.6;}}
.chat-input{display:flex;gap:10px;padding:12px 16px;border-top:1px solid var(--rule);}
#user-input{flex:1;resize:none;padding:9px 11px;font:15px/1.5 var(--sans);color:var(--ink);
  background:var(--paper);border:1px solid var(--rule);}
#send-btn{padding:0 18px;font:600 14px var(--sans);color:var(--surface);background:var(--green);
  border:none;cursor:pointer;}
#send-btn:disabled{opacity:.55;cursor:default;}
.chat-note{margin:0 0 18px;padding:12px 16px;font-size:14px;color:var(--ink);background:var(--surface);
  border:1px solid var(--rule);border-radius:3px;box-shadow:0 1px 3px rgba(0,0,0,.06);max-width:78ch;}
.chat-note summary{font-weight:600;cursor:pointer;}
.chat-note[open] summary{margin-bottom:8px;}
.chat-note p{margin:0 0 6px;}
.chat-note p:last-child{margin:0;}
.chat-shell{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:20px;align-items:start;}
.side-note{margin:0 0 14px;padding:14px 16px;background:var(--surface);border:1px solid var(--rule);
  border-radius:3px;box-shadow:0 1px 3px rgba(0,0,0,.06);}
.side-note h2{font-family:var(--serif);font-size:16px;margin:0 0 8px;color:var(--ink);}
.side-note p{margin:0 0 8px;font-size:13.5px;line-height:1.55;color:var(--ink);}
.side-note p:last-child{margin:0;}
@media (max-width:860px){.chat-shell{grid-template-columns:minmax(0,1fr);}}
"""


def render():
    options = "".join(f'<option value="{v}">{html.escape(t)}</option>' for v, t in ASSIGNMENTS)
    main = (
        '<header class="masthead">'
        '<div class="kicker">WRIT 20833 · after-hours tutor</div>'
        '<h1>Code Guide</h1>'
        '<p class="sub">Help with your homework and capstone when class isn’t in session.</p>'
        '</header>'
        '<details id="chat-note" class="chat-note" open>'  # chatbot.js remembers if a student closed it
        '<summary>About this tutor: optional, and sometimes wrong</summary>'
        '<p><strong>Optional, and still new.</strong> Using it is entirely your choice. Nothing in this course '
        'requires it, and choosing not to use it costs you nothing. It guides you toward your own answers; it '
        'won’t write your code, your topic names, or your essay.</p>'
        '<p><strong>It will sometimes be wrong.</strong> If it contradicts your notebook or the assignment, '
        '<strong>the notebook wins</strong>. When it gets something wrong, or you notice two course materials '
        'contradicting each other, press <strong>Export Chat</strong> and email the file to '
        '<a href="mailto:c.rode@tcu.edu">c.rode@tcu.edu</a>. The exact transcript is what makes a problem '
        'fixable, and nothing leaves your browser unless you send it.</p>'
        '</details>'
        '<div class="chat-shell">'
        '<section class="chat" aria-label="Code Guide chat">'
        '<div class="chat-bar">'
        '<label for="lesson-select">Working on</label>'
        '<select id="lesson-select">'
        '<option value="" disabled selected>Choose your assignment…</option>'
        f'{options}</select>'
        '<div class="chat-tools">'
        '<button id="export-btn" type="button" style="display:none">Export Chat</button>'
        '<button id="start-over-btn" type="button" style="display:none">Start Over</button>'
        '</div></div>'
        '<div id="messages" class="messages" aria-live="polite"></div>'  # chatbot.js renders the welcome
        '<form id="chat-form" class="chat-input">'
        '<label for="user-input" class="sr-only" style="position:absolute;left:-9999px">Your message</label>'
        '<textarea id="user-input" rows="1" '
        'placeholder="Type your message (Enter to send, Shift+Enter for a new line)"></textarea>'
        '<button type="submit" id="send-btn">Send</button>'
        '</form>'
        '</section>'
        '<aside class="chat-side">'
        '<div class="side-note">'
        '<h2>What this is not</h2>'
        '<p>It is <strong>not a substitute for class</strong>. If you missed a session, it won’t walk you '
        'through the code-along from the top. Work through the notebook and the mini-lecture, then bring the '
        'spot where you got stuck here.</p>'
        '<p>For <strong>deadlines, extensions, or submitting your work</strong>, see Dr. Rode.</p>'
        '</div>'
        '<div class="side-note">'
        '<h2>How to get a good answer</h2>'
        '<p>Paste the cell and the <strong>full error message</strong>, first line to last. “It doesn’t work” '
        'gives it nothing to go on; the cell plus the error gives it everything.</p>'
        '<p>Say what you expected to happen. Half of debugging is finding the gap between what you meant and '
        'what you wrote.</p>'
        '<p>Working with your own data? Paste a few example lines, not the whole file.</p>'
        '</div>'
        '<div class="side-note">'
        '<h2>Your conversations</h2>'
        '<p>Chats are saved <strong>in this browser only</strong>; the course doesn’t keep what you write, and '
        'there’s no login.</p>'
        '<p>To answer you, your messages pass through Cloudflare to Anthropic, the company that makes the '
        'Claude model behind the tutor. To prevent misuse, the course’s server keeps a counter for your network '
        'address that disappears about a day after your last message, and it counts which assignments and '
        'kinds of errors come up, never what anyone wrote.</p>'
        '<p><strong>Don’t paste personal information, passwords, or classmates’ work.</strong></p>'
        '</div>'
        '</aside>'
        '</div>'
        '<script src="render.js"></script>'
        '<script src="chatbot.js"></script>'
    )
    return PAGE("Code Guide — WRIT 20833", main, extra_css=CHAT_CSS,
                header=site_header(active="Resources", chat=bool(CHAT_API_URL)),
                footer=site_footer("WRIT 20833 · Code Guide · an optional after-hours tutor"),
                searchable=False)  # a chat window: nothing to find, and it may not be linked yet


def write_js():
    with open(JS_SRC, encoding="utf-8") as f:
        src = f.read()
    assert "__CHAT_API_URL__" in src, f"{JS_SRC} lost its __CHAT_API_URL__ placeholder"
    with open(JS_OUT, "w", encoding="utf-8") as f:
        f.write(src.replace("__CHAT_API_URL__", CHAT_API_URL))
    with open(RENDER_SRC, encoding="utf-8") as f, open(RENDER_OUT, "w", encoding="utf-8") as g:
        g.write(f.read())


if __name__ == "__main__":
    assert_accessible(CHAT_CSS)
    css = write_stylesheet(os.path.dirname(OUT) or ".")
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(render())
    write_js()
    print(f"wrote {OUT} ({os.path.getsize(OUT)} bytes) + {JS_OUT} + {css}")
    if not CHAT_API_URL:
        print("  note: CHAT_API_URL is empty — the page is built but NOT linked from index.html until it's set")
