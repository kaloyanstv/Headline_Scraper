# Headline Scraper & Sentiment Analyzer

## Project Description
The **Headline Scraper** is a Python-based tool designed to automatically collect news headlines from various web sources and analyze their sentiment. It scrapes real-time headlines based on a configurable JSON source file, processes the text to identify positive and negative stems using a predefined vocabulary, and outputs the scored articles into a structured CSV file. The project aims to provide a quick, automated way to gauge the general mood (positive, negative, or neutral) of the daily news cycle without manual reading.

## Class Structure
The project utilizes a 3-level Object-Oriented hierarchy exploring inheritance ("is-a" relationship) to model the data:

1. **`BaseContent`**: The root base class representing generic content.
   - *Encapsulation*: It holds a non-public `_source` attribute, exposed via a `@property` getter and a `@setter` that validates the source is a non-empty string.
   - *Polymorphism*: It implements the base `display_info()` method.
2. **`NewsArticle`**: Inherits from `BaseContent`. Represents a scraped news article.
   - *Encapsulation*: Adds a `_headline` attribute with proper validation via getters/setters.
   - *Polymorphism*: Overrides `display_info()` to include the headline.
3. **`AnalyzedNews`**: Inherits from `NewsArticle`. Represents a scored article.
   - *Encapsulation*: Adds `_sentiment_score` to store the calculated mood.
   - *Polymorphism*: Overrides `display_info()` to display the score and mood.
   - *Operator Overloading*: Overloads the less-than (`__lt__`) operator to allow sorting articles by their sentiment score.

Additionally, the project uses utility classes:
* **`NetworkManager`**: A utility class responsible for loading the JSON configurations and fetching HTML from the network using `requests` and `BeautifulSoup`.
* **`PulseAnalyzer`**: A utility class that loads the vocabulary, cleans text, and performs the sentiment analysis algorithm.

*Note: All public methods and classes are documented using the **Google docstring format**.*

## Special Functions & Algorithms
* **Data Manipulation & Filtering**: The scraping process (`NetworkManager.fetch_real_headlines`) filters out headlines shorter than 10 characters and limits the scrape to a maximum of 5 articles per source. The resulting objects are mapped into `AnalyzedNews` objects.
* **Sentiment Algorithm**: `PulseAnalyzer.score_article()` cleans the text by removing punctuation and converting to lowercase. It iterates through the words, checking for matches against predefined lists of positive and negative stems. The raw score is calculated as `((positive_matches - negative_matches) / total_words) * 100`, which is then adjusted and clamped between -100 (most negative) and 100 (most positive).
* **Sorting**: After all articles are analyzed, the overloaded `__lt__` operator allows the main application to use Python's built-in `.sort(reverse=True)` to order the articles from most positive to most negative before saving them to a file.

## How to Start and Work with the Program

### Prerequisites
Make sure you have the required external libraries installed:
```bash
pip install requests beautifulsoup4
```

### Running the Application
The application uses `argparse` so that file names are not hardcoded. You can run the program from the terminal. 

To run with default settings (reading from `sources.json`, using `sentiment_words.json`, and outputting to `headlines.csv`):
```bash
python3 main.py
```

To run with custom files, use the available command-line arguments:
```bash
python3 main.py --config custom_sources.json --vocab custom_words.json --output results.csv
```

### Running Unit Tests
The project includes extensive unit tests for the models and the analyzer. To run them:
```bash
python3 -m unittest tests/tests.py
```

### Generating Coverage Report
To generate a code coverage report while omitting the test files themselves from the statistics (as required), run:
```bash
coverage run --omit="tests/*" -m unittest tests/tests.py
coverage report
```
If you prefer an HTML report, run `coverage html` instead of `coverage report`.
