"""
API routes for version 1.
Defines all endpoints and their handlers.
"""
import logging
from flask import Blueprint, jsonify, g
from app.auth import require_auth
from app.api.v1.content import ContentAggregator

logger = logging.getLogger(__name__)

# Create Blueprint
api_v1 = Blueprint('api_v1', __name__)

# Initialize content aggregator
content_aggregator = ContentAggregator()


@api_v1.route('/health', methods=['GET'])
def health_check():
    """
    Health check endpoint (no authentication required).

    Returns:
        JSON response with service status
    """
    return jsonify({
        'status': 'healthy',
        'service': 'flask-api',
        'version': 'v1'
    }), 200


@api_v1.route('/content', methods=['GET'])
@require_auth
def get_content():
    """
    Get aggregated content (requires authentication).
    Fetches and curates daily fact, comedy quote, and random image.

    Returns:
        JSON response with curated content
    """
    try:
        user = g.user
        logger.info(f"Content requested by user: {user.get('preferred_username', 'unknown')}")

        content = content_aggregator.get_curated_content()

        return jsonify({
            'success': True,
            'data': content,
            'user': {
                'name': user.get('name', ''),
                'username': user.get('preferred_username', '')
            }
        }), 200

    except Exception as e:
        logger.error(f"Error fetching content: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'internal_server_error',
            'message': 'Failed to fetch content'
        }), 500


@api_v1.route('/content/fact', methods=['GET'])
@require_auth
def get_fact():
    """
    Get daily fact only (requires authentication).

    Returns:
        JSON response with fact
    """
    try:
        fact = content_aggregator.get_fact()
        return jsonify({
            'success': True,
            'data': fact
        }), 200
    except Exception as e:
        logger.error(f"Error fetching fact: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'internal_server_error',
            'message': 'Failed to fetch fact'
        }), 500


@api_v1.route('/content/quote', methods=['GET'])
@require_auth
def get_quote():
    """
    Get comedy quote only (requires authentication).

    Returns:
        JSON response with quote
    """
    try:
        quote = content_aggregator.get_quote()
        return jsonify({
            'success': True,
            'data': quote
        }), 200
    except Exception as e:
        logger.error(f"Error fetching quote: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'internal_server_error',
            'message': 'Failed to fetch quote'
        }), 500


@api_v1.route('/content/image', methods=['GET'])
@require_auth
def get_image():
    """
    Get random image only (requires authentication).

    Returns:
        JSON response with image
    """
    try:
        image = content_aggregator.get_image()
        return jsonify({
            'success': True,
            'data': image
        }), 200
    except Exception as e:
        logger.error(f"Error fetching image: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'internal_server_error',
            'message': 'Failed to fetch image'
        }), 500


@api_v1.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({
        'error': 'not_found',
        'message': 'The requested resource was not found'
    }), 404


@api_v1.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    logger.error(f"Internal server error: {str(error)}")
    return jsonify({
        'error': 'internal_server_error',
        'message': 'An internal error occurred'
    }), 500
