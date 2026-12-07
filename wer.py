"""WER / CER with light text normalisation for Telugu + English.

Kept separate from the notebook so the same scoring is used for the base
model and the adapter. Lower-cases Latin text, strips punctuation, and
collapses whitespace; does not touch Telugu characters apart from removing
the zero-width joiner/non-joiner, which Whisper outputs inconsistently.
"""
import re
import unicodedata

_PUNCT = re.compile(r"[^\w\s]", re.UNICODE)
_ZW = dict.fromkeys(map(ord, "‌‍"), None)


def normalise(text: str) -> str:
    text = unicodedata.normalize("NFC", text).translate(_ZW).lower()
    text = _PUNCT.sub(" ", text)
    return " ".join(text.split())


def _edits(ref, hyp):
    prev = list(range(len(hyp) + 1))
    for i, r in enumerate(ref, 1):
        cur = [i]
        for j, h in enumerate(hyp, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (r != h)))
        prev = cur
    return prev[-1]


def wer(refs, hyps):
    errs = total = 0
    for r, h in zip(refs, hyps):
        rw, hw = normalise(r).split(), normalise(h).split()
        errs += _edits(rw, hw)
        total += len(rw)
    return errs / max(total, 1)


def cer(refs, hyps):
    errs = total = 0
    for r, h in zip(refs, hyps):
        rc, hc = normalise(r).replace(" ", ""), normalise(h).replace(" ", "")
        errs += _edits(rc, hc)
        total += len(rc)
    return errs / max(total, 1)


if __name__ == "__main__":
    assert wer(["the cat sat"], ["the cat sat"]) == 0
    assert abs(wer(["the cat sat"], ["the bat sat down"]) - 2 / 3) < 1e-9
    assert normalise("Hello,  WORLD!") == "hello world"
    print("ok")
