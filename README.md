# Simple Text Summarizer (Extractive)

Small project: given a text file or paragraph, produce a short extractive summary using basic NLP (no big external models).

## Features
- Clean input text (lowercase, remove extra spaces)
- Split into sentences
- Score sentences based on word frequency
- Return top N sentences as a summary

## Tech
- Python 3
- `nltk` for sentence/token splitting (or simple `.split()` fallback)

## How to Run
```bash
pip install -r requirements.txt
python main.py --input sample.txt --sentences 3
```

## Ideas to Improve (for future commits)
- Add stopword removal
- Add CLI flag for summary length by percentage
- Add support for Nepali + English mixed text
- Wrap as a simple FastAPI endpoint
