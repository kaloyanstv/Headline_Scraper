"""Module for analyzing news headlines and calculating sentiment scores.

This module provides the PulseAnalyzer class which uses a predefined
vocabulary to assess the sentiment of a news headline.
"""

import re
import json
from models.articles import NewsArticle, AnalyzedNews


class PulseAnalyzer:
    """A static utility class to analyze sentiment in text.

    Attributes:
        pos_stems (list): A list of positive word stems.
        neg_stems (list): A list of negative word stems.
    """

    pos_stems = []
    neg_stems = []

    @classmethod
    def load_vocabulary(cls, filepath="sentiment_words.json"):
        """Loads the sentiment vocabulary from a JSON file.

        Args:
            filepath (str, optional): The path to the vocabulary file.
                Defaults to "sentiment_words.json".
        """
        with open(filepath, 'r', encoding='utf-8-sig') as file:
            data = json.load(file)

        cls.pos_stems = data.get("positive_stems", [])
        cls.neg_stems = data.get("negative_stems", [])

        print(f"Loaded {len(cls.pos_stems)} positive and "
              f"{len(cls.neg_stems)} negative stems.")

    @staticmethod
    def clean_text(text):
        """Cleans text by removing punctuation and converting to lowercase.

        Args:
            text (str): The raw text to clean.

        Returns:
            str: The cleaned string containing only letters, numbers, and spaces.
        """
        return re.sub(r'[^а-яА-Я0-9\s]', '', text)

    @classmethod
    def score_article(cls, article):
        """Scores an article based on its headline's sentiment.

        Args:
            article (NewsArticle): The article to be scored.

        Returns:
            AnalyzedNews: A new AnalyzedNews object containing the score.
        """
        clean_headline = cls.clean_text(article.headline).lower()
        words = clean_headline.split()

        pos_matches = 0
        neg_matches = 0

        for word in words:
            if any(stem in word for stem in cls.pos_stems):
                pos_matches += 1
            elif any(stem in word for stem in cls.neg_stems):
                neg_matches += 1

        total_words = len(words)

        if total_words == 0:
            score = 0
        else:
            raw_score = ((pos_matches - neg_matches) / total_words) * 100
            adjusted_score = raw_score * 4
            score = max(-100, min(100, int(round(adjusted_score))))

        return AnalyzedNews(
            source=article.source,
            headline=article.headline,
            sentiment_score=score
        )