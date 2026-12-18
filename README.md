# Wakhi Text-to-Speech · OmniVoice + LoRA

Wakhi (`wbl`) is spoken in Gojal (Upper Hunza, Pakistan) and in neighbouring areas of Afghanistan, Tajikistan and China. Very little speech technology exists for it. This repository shows a first, low-cost experiment: teaching an open text-to-speech model to read Wakhi better from a few minutes of recordings, on free cloud GPUs.

## Listen

Before/after samples of a Wakhi poem, read in a public Common Voice voice, are part of my application portfolio. They are not published here, because the poem (*Yem Spo Širin Tat Nan* by Nazir Ahmad Bulbul) belongs to its author. The notebook (step 9) shows how they were made.

## What was done

| Step | Details |
|---|---|
| Text | Poems from a printed Wakhi poetry book, typed from photos and proofread by a native speaker, in the book alphabet (x̌, ṣ̌, ẓ̌, γ, γ̌, δ, ϑ, ə, ы …) |
| Recordings | 165 clips, 12.4 minutes, one native speaker, mono 24 kHz 16-bit, recorded with a simple browser recorder |
| Split | 157 clips for training, 8 kept aside |
| Model | [OmniVoice](https://github.com/k2-fsa/OmniVoice) (k2-fsa), 0.6B parameters, which already supports Wakhi (about 11.7 hours in its training data) |
| Method | LoRA fine-tuning: learning rate 5e-5, 500 steps, checkpoint every 100 steps, fp16 |
| Hardware | Kaggle, 2 × NVIDIA T4 (free tier), about 15 minutes of training |

## What I found so far

- Among the checkpoints at 100 to 500 steps, **step 500 sounded best by ear**.
- The improvement is **clearest on poems from the same book** that were not in the training recordings. The before/after demo poem is one of these. On everyday Common Voice sentences the difference is smaller. This suggests the model mostly learned the style of this poet and this reader, which fits a 12-minute, single-speaker dataset.
- Writing the input text in the Common Voice spelling or the book spelling made **no clear difference** when listening. The main limit seems to be the small amount of audio and the single speaker, not the spelling.
- Next: a 1-to-5 listening test on 50 Common Voice test sentences, and more speakers through a community recording website.

These are early, small-scale results from one listener (a native speaker), not a formal evaluation.

## What's in this repository

| Path | What it is |
|---|---|
| `notebook/wakhi_omnivoice_lora_kaggle.ipynb` | The full Kaggle notebook: install, data preparation, training, checkpoint listening, and the before/after poem demo |
| `scripts/cv_to_book.py` | Converts Wakhi text from the Common Voice spelling (k̃h, s̃h, gh, ẽ, ũ …) to the book alphabet (x̌, ṣ̌, γ, ə, ы …) |

Example:

```
python scripts/cv_to_book.py "Dẽ k̃hũ domanem karti, da ne haldi."
Də x̌ы domanem karti, da ne haldi.
```

## Run it yourself

1. Create a Kaggle notebook and import `notebook/wakhi_omnivoice_lora_kaggle.ipynb` (*File → Import Notebook*).
2. Settings: **GPU T4 x2**, Internet **on**.
3. Add your recordings as a Kaggle dataset (`metadata.tsv` with `id`, `audio_path`, `sentence`, plus WAV files) and the Common Voice Wakhi corpus.
4. Run the cells in order. Each cell says what it does.

Tested on Kaggle in December 2026. LoRA support comes from the OmniVoice GitHub code, because the PyPI release at that time (0.2.1) did not include it yet. The notebook installs both.

## Privacy and ethics

- **Not included:** the training recordings, the trained adapters, the speaker's own voice sample and the full book text. The adapters learned the speaker's voice, so they stay private.
- **Demo voice:** the before/after samples use a Common Voice speaker (released as CC0) as the voice sample, not the speaker the model was trained on.
- The recordings were made by the project author, of their own voice, for this research.

## Related

- **[Wakhi Voice](https://naseeralam1.github.io/wakhi-voice-app/)** ([code](https://github.com/naseeralam1/wakhi-voice-app)): a phone-friendly website where Wakhi speakers can record Common Voice sentences, with consent, to grow the dataset. It works offline after the first visit and in English or Urdu.

## Credits and licences

- [OmniVoice](https://github.com/k2-fsa/OmniVoice) by k2-fsa, Apache-2.0.
- [Mozilla Common Voice](https://commonvoice.mozilla.org), Wakhi, CC0.
- Code in this repository: MIT licence (see `LICENSE`).

Author: Naseer Alam
