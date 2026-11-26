"""Reproduce the LDA output shown on draft slides 14-16.

Runs the notebook's own preprocessing and data with its settings
(num_topics=3, random_state=42, passes=10) and prints the top words
and each comment's dominant topic. Needs gensim (Python <= 3.13).

Run from any directory: python3 <path-to-this-file>
"""
from pathlib import Path
import collections
import json

from gensim import corpora
from gensim.models import LdaModel
import gensim
import numpy

ROOT = Path(__file__).resolve().parent.parent.parent
NOTEBOOK = ROOT / 'notebooks/codeAlongs/WRIT20833_Topic_Modeling_Gensim_2026.ipynb'

cells = [''.join(c['source']) for c in json.loads(NOTEBOOK.read_text())['cells']
         if c['cell_type'] == 'code']
ns = {}
exec(next(s for s in cells if 'stopwords = [' in s), ns)
exec(next(s for s in cells if 'def preprocess_for_topics' in s), ns)
exec(next(s for s in cells if 'docs = [' in s).split('# one list')[0], ns)
exec(next(s for s in cells if 'comments = [' in s), ns)


def run(texts, label):
    tokens = [ns['preprocess_for_topics'](t) for t in texts]
    dictionary = corpora.Dictionary(tokens)
    corpus = [dictionary.doc2bow(t) for t in tokens]
    model = LdaModel(corpus=corpus, id2word=dictionary, num_topics=3,
                     random_state=42, passes=10)
    counts = collections.Counter(w for t in tokens for w in t)
    once = sum(1 for n in counts.values() if n == 1)
    print(f'\n{label}: {len(texts)} docs, {len(dictionary)} unique words, {once} appear once')
    for k in range(3):
        print(f'  Topic {k}:', ', '.join(w for w, _ in model.show_topic(k, 6)))
    return model, corpus


print(f'gensim {gensim.__version__}, numpy {numpy.__version__}')
run(ns['docs'], 'Toy corpus (Part 1)')
model, corpus = run(ns['comments'], 'Debate comments (Part 3)')
print('\n  Dominant topic per comment:')
for text, bow in zip(ns['comments'], corpus):
    topic, share = max(model.get_document_topics(bow, minimum_probability=0), key=lambda x: x[1])
    print(f'  T{topic} {share:.2f}  {text}')
