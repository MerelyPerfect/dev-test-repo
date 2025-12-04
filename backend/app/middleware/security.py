"""
Security middleware for request validation and protection.
Implements rate limiting, input validation, and security headers.
"""
import logging
import time
from collections import defaultdict
from typing import Dict
from flask import request, jsonify
from functools import wraps

logger = logging.getLogger(__name__)


class SecurityMiddleware:
    """Middleware for security enhancements."""

    def __init__(self, app=None, rate_limit=60):
        self.rate_limit = rate_limit
        self.request_counts: Dict[str, list] = defaultdict(list)
        if app:
            self.init_app(app)

    def init_app(self, app):
        """Initialize middleware with Flask app."""
        app.before_request(self.before_request)
        app.after_request(self.after_request)

    def before_request(self):
        """Execute before each request."""
        # Rate limiting check
        if not self._check_rate_limit():
            return jsonify({
                'error': 'rate_limit_exceeded',
                'message': 'Too many requests. Please try again later.'
            }), 429

        # Log request
        logger.info(f"{request.method} {request.path} from {request.remote_addr}")

    def after_request(self, response):
        """Execute after each request to add security headers."""
        # Security headers
        response.headers['X-Content-Type-Options'] = 'nosniff'
        response.headers['X-Frame-Options'] = 'DENY'
        response.headers['X-XSS-Protection'] = '1; mode=block'
        response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
        response.headers['Content-Security-Policy'] = "default-src 'self'"

        return response

    def _check_rate_limit(self) -> bool:
        """
        Check if request is within rate limit.

        Returns:
            True if within limit, False otherwise
        """
        # Skip rate limiting for health check
        if request.path == '/health':
            return True

        client_ip = request.remote_addr
        current_time = time.time()

        # Clean old entries
        self.request_counts[client_ip] = [
            req_time for req_time in self.request_counts[client_ip]
            if current_time - req_time < 60
        ]

        # Check limit
        if len(self.request_counts[client_ip]) >= self.rate_limit:
            logger.warning(f"Rate limit exceeded for {client_ip}")
            return False

        # Add current request
        self.request_counts[client_ip].append(current_time)
        return True


def sanitize_input(f):
    """
    Decorator to sanitize input data.
    Removes potentially dangerous characters and validates input.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if request.is_json:
            data = request.get_json()
            # Basic sanitization - remove null bytes and excessive whitespace
            if isinstance(data, dict):
                for key, value in data.items():
                    if isinstance(value, str):
                        data[key] = value.replace('\x00', '').strip()

        return f(*args, **kwargs)

    return decorated_function
