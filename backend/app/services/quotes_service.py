"""
Comedy quotes service for fetching humorous quotes.
Implements caching and multiple fallback sources.
"""
import logging
import random
from typing import Optional, Dict, Any
from datetime import datetime
from cachetools import TTLCache
import requests

logger = logging.getLogger(__name__)


class QuotesService:
    """Service for fetching comedy quotes."""

    def __init__(self, cache_ttl: int = 1800):
        self.cache = TTLCache(maxsize=100, ttl=cache_ttl)
        self.fallback_quotes = [
            {
                'text': "I'm not superstitious, but I am a little stitious.",
                'author': 'Michael Scott'
            },
            {
                'text': "I haven't slept for ten days, because that would be too long.",
                'author': 'Mitch Hedberg'
            },
            {
                'text': "I used to think I was indecisive, but now I'm not so sure.",
                'author': 'Unknown'
            },
            {
                'text': "The road to success is dotted with many tempting parking spaces.",
                'author': 'Will Rogers'
            },
            {
                'text': "I'm on a whiskey diet. I've lost three days already.",
                'author': 'Tommy Cooper'
            },
            {
                'text': "My fake plants died because I did not pretend to water them.",
                'author': 'Mitch Hedberg'
            },
            {
                'text': "I intend to live forever. So far, so good.",
                'author': 'Steven Wright'
            },
            {
                'text': "A day without sunshine is like, you know, night.",
                'author': 'Steve Martin'
            },
            {
                'text': "I'm writing a book. I've got the page numbers done.",
                'author': 'Steven Wright'
            },
            {
                'text': "Before you marry a person, you should first make them use a computer with slow Internet to see who they really are.",
                'author': 'Will Ferrell'
            }
        ]

    def get_random_quote(self) -> Dict[str, Any]:
        """
        Get a random comedy quote with caching.

        Returns:
            Dict containing quote text, author, and metadata
        """
        # Generate cache key with some randomness to rotate quotes
        cache_key = f"quote_{random.randint(0, 20)}"

        # Check cache
        if cache_key in self.cache:
            logger.info("Returning cached quote")
            return self.cache[cache_key]

        # Try to fetch from external API
        try:
            quote = self._fetch_from_api()
            if quote:
                self.cache[cache_key] = quote
                return quote
        except Exception as e:
            logger.error(f"Error fetching quote from API: {str(e)}")

        # Fallback to local quotes
        quote = self._get_fallback_quote()
        self.cache[cache_key] = quote
        return quote

    def _fetch_from_api(self) -> Optional[Dict[str, Any]]:
        """
        Fetch quote from external API.

        Returns:
            Dict containing quote or None if failed
        """
        try:
            # Using ZenQuotes API for quotes
            response = requests.get(
                'https://zenquotes.io/api/random',
                timeout=5
            )
            response.raise_for_status()

            data = response.json()
            if data and len(data) > 0:
                return {
                    'text': data[0].get('q', ''),
                    'author': data[0].get('a', 'Unknown'),
                    'source': 'ZenQuotes API',
                    'category': 'inspirational',
                    'timestamp': datetime.utcnow().isoformat()
                }
        except Exception as e:
            logger.warning(f"Failed to fetch from ZenQuotes API: {str(e)}")

        # Try alternative API
        try:
            response = requests.get(
                'https://api.quotable.io/random',
                timeout=5,
                params={'tags': 'funny|humor'}
            )
            response.raise_for_status()

            data = response.json()
            return {
                'text': data.get('content', ''),
                'author': data.get('author', 'Unknown'),
                'source': 'Quotable API',
                'category': 'humor',
                'timestamp': datetime.utcnow().isoformat()
            }
        except Exception as e:
            logger.warning(f"Failed to fetch from Quotable API: {str(e)}")

        return None

    def _get_fallback_quote(self) -> Dict[str, Any]:
        """
        Get a fallback quote from local collection.

        Returns:
            Dict containing quote
        """
        quote_data = random.choice(self.fallback_quotes)
        return {
            'text': quote_data['text'],
            'author': quote_data['author'],
            'source': 'Local Collection',
            'category': 'comedy',
            'timestamp': datetime.utcnow().isoformat()
        }
