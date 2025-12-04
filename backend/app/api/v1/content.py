"""
Content aggregation logic.
Curates and combines content from multiple services.
"""
import logging
from typing import Dict, Any
from app.services import FactsService, QuotesService, ImagesService
from app.config import get_config

logger = logging.getLogger(__name__)
config = get_config()


class ContentAggregator:
    """Aggregates content from multiple services."""

    def __init__(self):
        self.facts_service = FactsService(cache_ttl=config.CACHE_TTL_FACTS)
        self.quotes_service = QuotesService(cache_ttl=config.CACHE_TTL_QUOTES)
        self.images_service = ImagesService(cache_ttl=config.CACHE_TTL_IMAGES)

    def get_curated_content(self) -> Dict[str, Any]:
        """
        Get curated content from all services.

        Returns:
            Dict containing fact, quote, and image
        """
        return {
            'fact': self.get_fact(),
            'quote': self.get_quote(),
            'image': self.get_image()
        }

    def get_fact(self) -> Dict[str, Any]:
        """Get daily fact."""
        return self.facts_service.get_daily_fact()

    def get_quote(self) -> Dict[str, Any]:
        """Get comedy quote."""
        return self.quotes_service.get_random_quote()

    def get_image(self) -> Dict[str, Any]:
        """Get random image."""
        return self.images_service.get_random_image()
