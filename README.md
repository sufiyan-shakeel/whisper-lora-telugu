# whisper-lora-telugu

Fine-tuning Whisper-small with LoRA on the Telugu portion of FLEURS, and measuring the change in WER and CER against the base model.

## Overview

Whisper-small is weak on Telugu out of the box. Full fine-tuning works but needs a lot of GPU memory and produces a 1 GB checkpoint per experiment. LoRA on the attention projections gets most of the gain with a 14 MB adapter and fits on a single T4.

I first did this kind of fine-tune at work on our own call audio, which I can't share. This repository repeats the method on a public dataset so it can be rerun by anyone. I tidied it up during my MSc at Strathclyde.

## Contents

| File | What it is |
|---|---|
| `finetune_whisper_lora.ipynb` | data prep, baseline scoring, LoRA training, evaluation |
| `wer.py` | WER and CER with the normalisation used throughout (`python wer.py` runs its self-checks) |

## Reproducing

```
pip install -r requirements.txt
jupyter lab finetune_whisper_lora.ipynb
```

Four epochs is under an hour on a 24 GB card and a good deal longer on a T4. Results vary a little between runs, so if you compare settings, compare them on the same seed and the same test split.

## Caveats

- FLEURS is clean read speech. Numbers here say little about noisy, code-mixed phone calls.
- Telugu word segmentation in the references is inconsistent, which inflates WER. Treat CER as the main metric.
- The `wer.py` normalisation is deliberately simple; it is not the Whisper English normaliser.
