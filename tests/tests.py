"""Unit tests for the Headline Scraper project.

This module contains test cases for the models and analyzer components.
"""

import unittest
from models.articles import BaseContent, NewsArticle, AnalyzedNews
from core.analyzer import PulseAnalyzer

class TestBaseContent(unittest.TestCase):
    def test_valid_source(self):
        content = BaseContent("Reuters")
        self.assertEqual(content.source, "Reuters")

    def test_source_strips_whitespace(self):
        content = BaseContent("  BBC  ")
        self.assertEqual(content.source, "BBC")

    def test_empty_source_raises(self):
        with self.assertRaises(ValueError):
            BaseContent("")

    def test_whitespace_only_source_raises(self):
        with self.assertRaises(ValueError):
            BaseContent("   ")

class TestNewsArticle(unittest.TestCase):
    def test_valid_article(self):
        article = NewsArticle("Dnevnik", "Economy grows by 3%")
        self.assertEqual(article.source, "Dnevnik")
        self.assertEqual(article.headline, "Economy grows by 3%")

    def test_empty_headline_raises(self):
        with self.assertRaises(ValueError):
            NewsArticle("Source", "")

    def test_headline_strips_whitespace(self):
        article = NewsArticle("Source", "  Some headline  ")
        self.assertEqual(article.headline, "Some headline")

    def test_inherits_source_validation(self):
        with self.assertRaises(ValueError):
            NewsArticle("", "A headline")

class TestAnalyzedNews(unittest.TestCase):
    def test_default_score_is_zero(self):
        article = AnalyzedNews("Source", "Headline")
        self.assertEqual(article.sentiment_score, 0)

    def test_positive_score(self):
        article = AnalyzedNews("Source", "Headline", 75)
        self.assertEqual(article.sentiment_score, 75)

    def test_negative_score(self):
        article = AnalyzedNews("Source", "Headline", -50)
        self.assertEqual(article.sentiment_score, -50)

    def test_invalid_score_raises(self):
        with self.assertRaises(ValueError):
            AnalyzedNews("Source", "Headline", "bad")

    def test_display_info_positive(self):
        article = AnalyzedNews("Nova", "Great news", 80)
        self.assertIn("Positive", article.display_info())
        self.assertIn("80", article.display_info())

    def test_display_info_negative(self):
        article = AnalyzedNews("Nova", "Crisis hits", -40)
        self.assertIn("Negative", article.display_info())

    def test_display_info_neutral(self):
        article = AnalyzedNews("Nova", "Nothing happened", 0)
        self.assertIn("Neutral", article.display_info())

    def test_less_than_operator(self):
        low = AnalyzedNews("A", "Headline", -20)
        high = AnalyzedNews("B", "Headline", 60)
        self.assertTrue(low < high)
        self.assertFalse(high < low)

    def test_lt_with_non_analyzed_news(self):
        article = AnalyzedNews("A", "Headline", 10)
        result = article.__lt__("not an article")
        self.assertEqual(result, NotImplemented)

class TestPolymorphism(unittest.TestCase):
    def test_base_display(self):
        obj = BaseContent("X")
        self.assertNotIn("Score", obj.display_info())

    def test_article_display(self):
        obj = NewsArticle("X", "Some title")
        self.assertIn("Some title", obj.display_info())
        self.assertNotIn("Score", obj.display_info())

    def test_analyzed_display(self):
        obj = AnalyzedNews("X", "Some title", 5)
        self.assertIn("Score", obj.display_info())

class TestPulseAnalyzer(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        PulseAnalyzer.pos_stems = ["успех", "побед", "растеж"]
        PulseAnalyzer.neg_stems = ["криз", "загуб", "смърт"]

    def test_positive_headline(self):
        article = NewsArticle("Test", "успехът е налице")
        result = PulseAnalyzer.score_article(article)
        self.assertGreater(result.sentiment_score, 0)

    def test_negative_headline(self):
        article = NewsArticle("Test", "голяма криза в страната")
        result = PulseAnalyzer.score_article(article)
        self.assertLess(result.sentiment_score, 0)

    def test_neutral_headline(self):
        article = NewsArticle("Test", "правителството проведе среща днес")
        result = PulseAnalyzer.score_article(article)
        self.assertEqual(result.sentiment_score, 0)

    def test_score_within_bounds(self):
        article = NewsArticle("Test", "успех успех успех победа растеж")
        result = PulseAnalyzer.score_article(article)
        self.assertLessEqual(result.sentiment_score, 100)
        self.assertGreaterEqual(result.sentiment_score, -100)

    def test_returns_analyzed_news(self):
        article = NewsArticle("Test", "заглавие")
        result = PulseAnalyzer.score_article(article)
        self.assertIsInstance(result, AnalyzedNews)

if __name__ == "__main__":
    unittest.main()