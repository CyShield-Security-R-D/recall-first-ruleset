#!/usr/bin/env python3
"""Assemble report section 30 (out/artifact/part4h.html) from the hand-written prose in
out/artifact/part4h.src.html and the generated tables in out/artifact/part4h.tables.html
(scripts/artifact_verifier_models_section.py), so no table figure is typed by hand.
The tables file holds three blocks in order: held-out, production, development."""
import pathlib
A = pathlib.Path('/home/user/vygl_evaluation/out/artifact')
src = (A / 'part4h.src.html').read_text()
blocks = ['  <div class="tscroll"' + b.rstrip() for b in (A / 'part4h.tables.html').read_text().split('  <div class="tscroll"')[1:]]
assert len(blocks) == 3, len(blocks)
for mark, block in zip(('<!--T:heldout-->', '<!--T:prod-->', '<!--T:dev-->'), blocks):
    assert src.count(mark) == 1, mark
    src = src.replace(mark, block)
(A / 'part4h.html').write_text(src)
print('part4h.html', len(src), 'bytes')
