"""Main entry point for the Headline Scraper project.

This script ties together network scraping, sentiment analysis, and
data persistence, executing the main application flow.
"""

import argparse
import csv
from core.network import NetworkManager
from core.analyzer import PulseAnalyzer
from models.articles import NewsArticle


def parse_args():
    """Parses command line arguments.

    Returns:
        argparse.Namespace: The parsed arguments including output,
            config, and vocab file paths.
    """
    parser = argparse.ArgumentParser(description="Headline Scraper")
    parser.add_argument("--output", type=str, default="headlines.csv")
    parser.add_argument("--config", type=str, default="sources.json")
    parser.add_argument("--vocab", type=str, default="sentiment_words.json")
    return parser.parse_args()


def build_articles(raw_data):
    """Converts raw data dictionaries into NewsArticle objects.

    Args:
        raw_data (list): A list of dictionaries containing 'source' and 'title'.

    Returns:
        list: A list of NewsArticle instances.
    """
    return [NewsArticle(source=item["source"], headline=item["title"])
            for item in raw_data]


def save_results(analyzed_articles, output_path):
    """Saves the analyzed articles to a CSV file.

    Args:
        analyzed_articles (list): A list of AnalyzedNews instances.
        output_path (str): The path to the output CSV file.
    """
    with open(output_path, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(["Source", "Headline", "Sentiment Score (-100 to 100)"])
        for art in analyzed_articles:
            print(art.display_info())
            writer.writerow([art.source, art.headline, art.sentiment_score])


def main():
    """Main execution function of the application."""
    args = parse_args()

    print(f"Loading sentiment vocabulary from '{args.vocab}'...")
    PulseAnalyzer.load_vocabulary(args.vocab)

    print(f"Loading news sources from '{args.config}'...")
    sources = NetworkManager.load_sources(args.config)

    if not sources:
        print("No sources found in config. Please check your JSON file.")
        return

    print("\nFetching headlines...")
    raw_data = NetworkManager.fetch_real_headlines(sources)

    if not raw_data:
        print("No headlines could be fetched. Check your network connection.")
        return

    print(f"\nScoring {len(raw_data)} headlines...")
    articles = build_articles(raw_data)
    analyzed_articles = [PulseAnalyzer.score_article(a) for a in articles]
    analyzed_articles.sort(reverse=True)

    print(f"\nSaving results to '{args.output}'...")
    save_results(analyzed_articles, args.output)

    print("\nDone! Headlines saved.")


if __name__ == "__main__":
    main()