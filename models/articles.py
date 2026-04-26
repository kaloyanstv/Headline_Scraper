"""Module containing the data models for news articles.

This module defines a three-level class hierarchy representing different
states of a scraped news article, from a basic content wrapper up to an
analyzed news article with sentiment scoring.
"""


class BaseContent:
    """Base class representing generic content with a source.
    
    Attributes:
        source (str): The origin of the content.
    """

    def __init__(self, source):
        """Initializes BaseContent with a source.

        Args:
            source (str): The origin of the content.
        """
        self.source = source

    @property
    def source(self):
        """str: Gets the source of the content."""
        return self._source

    @source.setter
    def source(self, value):
        """Sets the source of the content.

        Args:
            value (str): The new source.

        Raises:
            ValueError: If the source is not a non-empty string.
        """
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Source must be a non-empty string.")
        self._source = value.strip()

    def display_info(self):
        """Returns a string representation of the content info.

        Returns:
            str: The basic information about the content.
        """
        return f"Content from: {self.source}"


class NewsArticle(BaseContent):
    """Represents a news article with a headline.

    Inherits from BaseContent.

    Attributes:
        headline (str): The headline of the news article.
    """

    def __init__(self, source, headline):
        """Initializes NewsArticle with source and headline.

        Args:
            source (str): The origin of the news article.
            headline (str): The headline text.
        """
        super().__init__(source)
        self.headline = headline

    @property
    def headline(self):
        """str: Gets the headline of the article."""
        return self._headline

    @headline.setter
    def headline(self, value):
        """Sets the headline of the article.

        Args:
            value (str): The new headline.

        Raises:
            ValueError: If the headline is not a non-empty string.
        """
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Headline must be a non-empty string.")
        self._headline = value.strip()

    def display_info(self):
        """Returns a string representation of the article info.

        Returns:
            str: The source and headline of the article.
        """
        return f"[{self.source}] {self.headline}"


class AnalyzedNews(NewsArticle):
    """Represents a news article that has been analyzed for sentiment.

    Inherits from NewsArticle.

    Attributes:
        sentiment_score (int): The sentiment score from -100 to 100.
    """

    def __init__(self, source, headline, sentiment_score=0):
        """Initializes AnalyzedNews with a sentiment score.

        Args:
            source (str): The origin of the news article.
            headline (str): The headline text.
            sentiment_score (int, optional): The sentiment score. Defaults to 0.
        """
        super().__init__(source, headline)
        self.sentiment_score = sentiment_score

    @property
    def sentiment_score(self):
        """int: Gets the sentiment score of the article."""
        return self._sentiment_score

    @sentiment_score.setter
    def sentiment_score(self, value):
        """Sets the sentiment score of the article.

        Args:
            value (int or float): The new sentiment score.

        Raises:
            ValueError: If the score is not a number.
        """
        if not isinstance(value, (int, float)):
            raise ValueError("Sentiment score must be a number.")
        self._sentiment_score = int(value)

    def display_info(self):
        """Returns a string representation of the analyzed article.

        Returns:
            str: The source, headline, score, and sentiment mood.
        """
        if self.sentiment_score > 0:
            mood = "Positive"
        elif self.sentiment_score < 0:
            mood = "Negative"
        else:
            mood = "Neutral"
        return f"[{self.source}] {self.headline} | Score: {self.sentiment_score} ({mood})"

    def __lt__(self, other):
        """Compares this article with another based on sentiment score.

        Args:
            other (AnalyzedNews): Another AnalyzedNews instance.

        Returns:
            bool: True if this article's score is less than the other's.
        """
        if not isinstance(other, AnalyzedNews):
            return NotImplemented
        return self.sentiment_score < other.sentiment_score