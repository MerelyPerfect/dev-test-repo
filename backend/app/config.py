"""
Application configuration module.
Centralizes all configuration management with environment-specific settings.
"""
import os
from typing import List
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Base configuration class with common settings."""

    # Flask
    SECRET_KEY = os.getenv('FLASK_SECRET_KEY', 'dev-secret-key-change-in-production')
    FLASK_ENV = os.getenv('FLASK_ENV', 'production')

    # Azure AD
    AZURE_AD_TENANT_ID = os.getenv('AZURE_AD_TENANT_ID')
    AZURE_AD_CLIENT_ID = os.getenv('AZURE_AD_CLIENT_ID')
    AZURE_AD_CLIENT_SECRET = os.getenv('AZURE_AD_CLIENT_SECRET')
    AZURE_AD_AUTHORITY = f"https://login.microsoftonline.com/{AZURE_AD_TENANT_ID}"
    AZURE_AD_SCOPE = ["User.Read"]

    # API Configuration
    API_VERSION = os.getenv('API_VERSION', 'v1')
    API_PREFIX = f'/api/{API_VERSION}'

    # External APIs
    UNSPLASH_ACCESS_KEY = os.getenv('UNSPLASH_ACCESS_KEY')

    # CORS
    ALLOWED_ORIGINS = os.getenv('ALLOWED_ORIGINS', 'http://localhost:3000').split(',')

    # Rate Limiting
    RATE_LIMIT_PER_MINUTE = int(os.getenv('RATE_LIMIT_PER_MINUTE', 60))

    # Logging
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')

    # Cache TTL (seconds)
    CACHE_TTL_FACTS = 3600  # 1 hour
    CACHE_TTL_QUOTES = 1800  # 30 minutes
    CACHE_TTL_IMAGES = 600   # 10 minutes

    @staticmethod
    def validate():
        """Validate required configuration."""
        required = [
            'AZURE_AD_TENANT_ID',
            'AZURE_AD_CLIENT_ID',
        ]
        missing = [key for key in required if not os.getenv(key)]
        if missing:
            raise ValueError(f"Missing required environment variables: {', '.join(missing)}")


class DevelopmentConfig(Config):
    """Development environment configuration."""
    DEBUG = True
    FLASK_ENV = 'development'


class ProductionConfig(Config):
    """Production environment configuration."""
    DEBUG = False
    FLASK_ENV = 'production'


class TestingConfig(Config):
    """Testing environment configuration."""
    TESTING = True
    FLASK_ENV = 'testing'


config_by_name = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': ProductionConfig
}


def get_config() -> Config:
    """Get configuration based on environment."""
    env = os.getenv('FLASK_ENV', 'production')
    return config_by_name.get(env, ProductionConfig)
