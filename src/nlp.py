"""
Local NLP module using NLTK
"""

import threading

from dataclasses import dataclass, field

import nltk

from nltk.sentiment import SentimentIntensityAnalyzer
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords
from collections import Counter

# Download required datasets once
nltk.download("punkt")
nltk.download("stopwords")
nltk.download("vader_lexicon")


@dataclass
class NLPResult:
    sentiment: str = "neutral"

    sentiment_scores: dict = field(
        default_factory=dict
    )

    summary: str = ""

    keywords: list[str] = field(
        default_factory=list
    )


class NLPAnalyzer:
    def __init__(self):
        self.on_result = None
        self.on_error = None
        self.on_start = None
        self.on_end = None

        self.analyzer = SentimentIntensityAnalyzer()

    # ──────────────────────────────────────────────────────────────
    # Public API
    # ──────────────────────────────────────────────────────────────

    def analyze(self, text: str):
        if not text.strip():
            return

        thread = threading.Thread(
            target=self._run,
            args=(text,),
            daemon=True,
        )

        thread.start()

    # ──────────────────────────────────────────────────────────────
    # Internal Logic
    # ──────────────────────────────────────────────────────────────

    def _run(self, text: str):
        if self.on_start:
            self.on_start()

        try:
            scores = self.analyzer.polarity_scores(text)

            compound = scores["compound"]

            if compound >= 0.05:
                sentiment = "positive"

            elif compound <= -0.05:
                sentiment = "negative"

            else:
                sentiment = "neutral"

            # Tokenize
            words = word_tokenize(text.lower())

            stop_words = set(stopwords.words("english"))

            filtered = [
                w for w in words
                if w.isalnum() and w not in stop_words
            ]

            # Keywords
            freq = Counter(filtered)

            keywords = [
                word for word, _ in freq.most_common(8)
            ]

            # Simple summary
            sentences = sent_tokenize(text)

            summary = ""

            if sentences:
                summary = " ".join(sentences[:2])

            result = NLPResult(
                sentiment=sentiment,

                sentiment_scores={
                    "positive": scores["pos"],
                    "negative": scores["neg"],
                    "neutral": scores["neu"],
                },

                summary=summary,

                keywords=keywords,
            )

            if self.on_result:
                self.on_result(result)

        except Exception as exc:
            if self.on_error:
                self.on_error(str(exc))

        finally:
            if self.on_end:
                self.on_end()