import argparse
from pathlib import Path
from collections import Counter

try:
    import nltk
    from nltk.tokenize import sent_tokenize, word_tokenize
except ImportError:  # fallback if nltk is not installed yet
    nltk = None


def load_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def simple_sentence_split(text: str):
    # Very naive fallback if nltk is not available
    return [s.strip() for s in text.replace("\n", " ").split(".") if s.strip()]


def tokenize_words(text: str):
    if nltk is not None:
        return word_tokenize(text)
    return text.split()


def summarize(text: str, num_sentences: int = 3) -> str:
    if not text.strip():
        return ""

    if nltk is not None:
        sentences = sent_tokenize(text)
    else:
        sentences = simple_sentence_split(text)

    if not sentences:
        return ""

    words = tokenize_words(text.lower())
    freq = Counter(words)

    sentence_scores = []
    for sent in sentences:
        sent_words = tokenize_words(sent.lower())
        score = sum(freq.get(w, 0) for w in sent_words)
        sentence_scores.append((score, sent))

    top = sorted(sentence_scores, key=lambda x: x[0], reverse=True)[:num_sentences]
    # Keep the original order based on the original sentences list
    selected = [s for _, s in top]
    ordered = [s for s in sentences if s in selected]
    return " ".join(ordered)


def main():
    parser = argparse.ArgumentParser(description="Simple extractive text summarizer")
    parser.add_argument("--input", type=str, required=True, help="Path to input .txt file")
    parser.add_argument("--sentences", type=int, default=3, help="Number of sentences in summary")
    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        print(f"Input file not found: {input_path}")
        return

    if nltk is not None:
        try:
            nltk.data.find("tokenizers/punkt")
        except LookupError:
            print("Downloading NLTK punkt tokenizer...")
            nltk.download("punkt")

    text = load_text(input_path)
    summary = summarize(text, num_sentences=args.sentences)
    print("\n=== SUMMARY ===\n")
    print(summary)


if __name__ == "__main__":
    main()
