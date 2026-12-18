"""Convert Wakhi text from the Common Voice spelling to the book alphabet.

Common Voice writes Wakhi with English-style letter pairs and a tilde (~) mark,
for example  k̃h, s̃h, gh, dh, ẽ, ũ.  The printed Wakhi books use single letters
instead, for example  x̌, ṣ̌, γ, δ, ə, ы.  The sounds are the same; only the writing differs.

Usage:
    python cv_to_book.py "Dẽ k̃hũ domanem karti, da ne haldi."
    python cv_to_book.py input.txt > output.txt      (one sentence per line)

The conversion is automatic. Words borrowed from English (for example "The") and
typing mistakes in the source can come out wrong, so check the output.
"""
import sys
import unicodedata as ud

T = '\u0303'  # combining tilde

# Longest patterns first, so "k̃h" is handled before "kh".
PAIRS = [
    ('s' + T + 'h', 'ṣ̌'), ('z' + T + 'h', 'ẓ̌'), ('c' + T + 'h', 'č̣'), ('k' + T + 'h', 'x̌'), ('g' + T + 'h', 'γ̌'),
    ('sh', 'š'), ('zh', 'ž'), ('ch', 'č'), ('kh', 'x'), ('gh', 'γ'), ('dh', 'δ'), ('th', 'ϑ'),
    ('j' + T + 'h', 'ǰ'), ('z' + T, 'ʒ'), ('j' + T, 'ǰ'), ('t' + T, 'ṭ'), ('d' + T, 'ḍ'), ('e' + T, 'ə'), ('u' + T, 'ы'),
]
UPPER = {'ы': 'Ы', 'ϑ': 'Θ'}


def _nfc(s):
    return ud.normalize('NFC', s)


def to_book(text):
    s = _nfc(text)
    for cv, book in PAIRS:
        s = s.replace(_nfc(cv), _nfc(book))
        cap_cv = _nfc(cv[0].upper() + cv[1:])
        cap_book = UPPER.get(book, _nfc(book[0].upper() + book[1:]))
        s = s.replace(cap_cv, cap_book)
    return _nfc(s)


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    arg = sys.argv[1]
    try:
        lines = open(arg, encoding='utf-8').read().splitlines()
    except (FileNotFoundError, OSError):
        lines = [arg]
    for line in lines:
        print(to_book(line))
