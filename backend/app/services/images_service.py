"""
Images service for fetching random images from Unsplash.
Implements caching and fallback placeholder images.
"""
import logging
import random
from typing import Optional, Dict, Any
from datetime import datetime
from cachetools import TTLCache
import requests
from app.config import get_config

logger = logging.getLogger(__name__)
config = get_config()


class ImagesService:
    """Service for fetching random images."""

    def __init__(self, cache_ttl: int = 600):
        self.cache = TTLCache(maxsize=50, ttl=cache_ttl)
        self.unsplash_access_key = config.UNSPLASH_ACCESS_KEY
        self.fallback_images = [
            {
                'url': 'https://images.unsplash.com/photo-1506905925346-21bda4d32df4',
                'photographer': 'Unsplash',
                'description': 'Mountain landscape'
            },
            {
                'url': 'https://images.unsplash.com/photo-1469474968028-56623f02e42e',
                'photographer': 'Unsplash',
                'description': 'Nature scene'
            },
            {
                'url': 'https://images.unsplash.com/photo-1447752875215-b2761acb3c5d',
                'photographer': 'Unsplash',
                'description': 'Forest path'
            }
        ]

    def get_random_image(self) -> Dict[str, Any]:
        """
        Get a random image with caching.

        Returns:
            Dict containing image URL and metadata
        """
        # Generate cache key with rotation
        cache_key = f"image_{random.randint(0, 10)}"

        # Check cache
        if cache_key in self.cache:
            logger.info("Returning cached image")
            return self.cache[cache_key]

        # Try to fetch from Unsplash
        if self.unsplash_access_key:
            try:
                image = self._fetch_from_unsplash()
                if image:
                    self.cache[cache_key] = image
                    return image
            except Exception as e:
                logger.error(f"Error fetching image from Unsplash: {str(e)}")

        # Fallback to placeholder
        image = self._get_fallback_image()
        self.cache[cache_key] = image
        return image

    def _fetch_from_unsplash(self) -> Optional[Dict[str, Any]]:
        """
        Fetch random image from Unsplash API.

        Returns:
            Dict containing image data or None if failed
        """
        try:
            headers = {
                'Authorization': f'Client-ID {self.unsplash_access_key}'
            }

            response = requests.get(
                'https://api.unsplash.com/photos/random',
                headers=headers,
                params={
                    'query': 'nature,landscape,city,travel',
                    'orientation': 'landscape'
                },
                timeout=5
            )
            response.raise_for_status()

            data = response.json()
            return {
                'url': data['urls']['regular'],
                'thumbnail': data['urls']['small'],
                'photographer': data['user']['name'],
                'photographer_url': data['user']['links']['html'],
                'description': data.get('description', data.get('alt_description', 'Random image')),
                'source': 'Unsplash',
                'timestamp': datetime.utcnow().isoformat()
            }
        except Exception as e:
            logger.warning(f"Failed to fetch from Unsplash: {str(e)}")
            return None

    def _get_fallback_image(self) -> Dict[str, Any]:
        """
        Get a fallback image from local collection.

        Returns:
            Dict containing image data
        """
        image_data = random.choice(self.fallback_images)
        return {
            'url': image_data['url'],
            'thumbnail': image_data['url'],
            'photographer': image_data['photographer'],
            'photographer_url': 'https://unsplash.com',
            'description': image_data['description'],
            'source': 'Fallback Collection',
            'timestamp': datetime.utcnow().isoformat()
        }
