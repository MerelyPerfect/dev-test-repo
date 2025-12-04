"""
Facts service for fetching daily facts.
Implements caching and fallback mechanisms.
"""
import logging
import random
from typing import Optional, Dict, Any
from datetime import datetime, timedelta
from cachetools import TTLCache
import requests

logger = logging.getLogger(__name__)


class FactsService:
    """Service for fetching interesting daily facts."""

    def __init__(self, cache_ttl: int = 3600):
        self.cache = TTLCache(maxsize=100, ttl=cache_ttl)
        self.fallback_facts = [
            "The Earth's rotation is gradually slowing down.",
            "Honey never spoils. Archaeologists have found 3000-year-old honey in Egyptian tombs that's still edible.",
            "The human brain uses 20% of the body's energy despite being only 2% of body mass.",
            "There are more stars in the universe than grains of sand on all Earth's beaches.",
            "A day on Venus is longer than its year.",
            "Octopuses have three hearts and blue blood.",
            "Bananas are berries, but strawberries aren't.",
            "The shortest war in history lasted 38 minutes between Britain and Zanzibar.",
            "Polar bears' skin is actually black under their white fur.",
            "A group of flamingos is called a 'flamboyance'."
        ]

    def get_daily_fact(self) -> Dict[str, Any]:
        """
        Get a daily fact with caching.

        Returns:
            Dict containing fact text and metadata
        """
        cache_key = f"fact_{datetime.now().strftime('%Y-%m-%d')}"

        # Check cache
        if cache_key in self.cache:
            logger.info("Returning cached fact")
            return self.cache[cache_key]

        # Try to fetch from external API
        try:
            fact = self._fetch_from_api()
            if fact:
                self.cache[cache_key] = fact
                return fact
        except Exception as e:
            logger.error(f"Error fetching fact from API: {str(e)}")

        # Fallback to local facts
        fact = self._get_fallback_fact()
        self.cache[cache_key] = fact
        return fact

    def _fetch_from_api(self) -> Optional[Dict[str, Any]]:
        """
        Fetch fact from external API (Using Numbers API as example).

        Returns:
            Dict containing fact or None if failed
        """
        try:
            # Using Numbers API for interesting facts
            response = requests.get(
                'http://numbersapi.com/random/trivia',
                timeout=5,
                params={'json': 'true'}
            )
            response.raise_for_status()

            data = response.json()
            return {
                'text': data.get('text', ''),
                'source': 'Numbers API',
                'category': 'trivia',
                'timestamp': datetime.utcnow().isoformat()
            }
        except Exception as e:
            logger.warning(f"Failed to fetch from Numbers API: {str(e)}")
            return None

    def _get_fallback_fact(self) -> Dict[str, Any]:
        """
        Get a fallback fact from local collection.

        Returns:
            Dict containing fact
        """
        fact_text = random.choice(self.fallback_facts)
        return {
            'text': fact_text,
            'source': 'Local Collection',
            'category': 'general',
            'timestamp': datetime.utcnow().isoformat()
        }
