"""Module for handling network requests and parsing.

This module provides the NetworkManager class to load sources and fetch
headlines from the network.
"""

import json
import requests
from bs4 import BeautifulSoup


class NetworkManager:
    """A static utility class to manage network operations.

    Provides methods to load configurations and scrape headlines from
    specified news sources.
    """

    _HEADERS = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        )
    }

    @staticmethod
    def load_sources(filepath):
        """Loads the news sources from a JSON file.

        Args:
            filepath (str): The path to the JSON configuration file.

        Returns:
            list: A list of dictionaries representing the news sources.
        """
        try:
            with open(filepath, 'r', encoding='utf-8') as file:
                data = json.load(file)
                return data.get("news_sources", [])
        except FileNotFoundError:
            print(f"Config file not found: '{filepath}'")
            return []
        except json.JSONDecodeError as e:
            print(f"Failed to parse config file '{filepath}': {e}")
            return []

    @staticmethod
    def fetch_real_headlines(sources):
        """Fetches headlines from the given sources.

        Args:
            sources (list): A list of dictionaries, each containing
                details like url, name, tag, and class_name.

        Returns:
            list: A list of dictionaries representing scraped articles
                with keys 'source' and 'title'.
        """
        articles = []

        for source in sources:
            print(f"  Scraping {source['name']}...")
            try:
                response = requests.get(
                    source['url'],
                    timeout=10,
                    headers=NetworkManager._HEADERS
                )
                response.encoding = 'utf-8'
                soup = BeautifulSoup(response.text, 'html.parser')

                if source.get('class_name'):
                    elements = soup.find_all(
                        source['tag'],
                        class_=source['class_name']
                    )
                else:
                    elements = soup.find_all(source['tag'])

                count = 0
                for el in elements:
                    if count >= 5:
                        break
                    title = el.get_text(strip=True)
                    if title and len(title) > 10:
                        articles.append(
                            {"source": source['name'], "title": title}
                        )
                        count += 1

            except requests.exceptions.RequestException as e:
                print(f"  Could not reach {source['name']}: {e}")

        return articles