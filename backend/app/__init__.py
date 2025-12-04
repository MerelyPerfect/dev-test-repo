"""
Flask application factory.
Creates and configures the Flask application instance.
"""
import logging
from flask import Flask, jsonify
from flask_cors import CORS
from app.config import get_config
from app.middleware import SecurityMiddleware
from app.api.v1 import api_v1


def create_app(config_name='default'):
    """
    Application factory pattern.

    Args:
        config_name: Configuration environment name

    Returns:
        Configured Flask application
    """
    app = Flask(__name__)

    # Load configuration
    config = get_config()
    app.config.from_object(config)

    # Setup logging
    setup_logging(config.LOG_LEVEL)

    # Initialize CORS
    CORS(app, resources={
        r"/api/*": {
            "origins": config.ALLOWED_ORIGINS,
            "methods": ["GET", "POST", "OPTIONS"],
            "allow_headers": ["Content-Type", "Authorization"],
            "expose_headers": ["Content-Type"],
            "supports_credentials": True
        }
    })

    # Initialize security middleware
    security = SecurityMiddleware(rate_limit=config.RATE_LIMIT_PER_MINUTE)
    security.init_app(app)

    # Register blueprints
    app.register_blueprint(api_v1, url_prefix=f'{config.API_PREFIX}')

    # Health check endpoint (global, no auth required)
    @app.route('/health', methods=['GET'])
    def health():
        return jsonify({
            'status': 'healthy',
            'service': 'flask-api',
            'version': config.API_VERSION
        }), 200

    # Root endpoint
    @app.route('/', methods=['GET'])
    def root():
        return jsonify({
            'service': 'Flask REST API',
            'version': config.API_VERSION,
            'endpoints': {
                'health': '/health',
                'api': config.API_PREFIX
            }
        }), 200

    # Global error handlers
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({
            'error': 'not_found',
            'message': 'The requested resource was not found'
        }), 404

    @app.errorhandler(500)
    def internal_error(error):
        logging.error(f"Internal server error: {str(error)}")
        return jsonify({
            'error': 'internal_server_error',
            'message': 'An internal error occurred'
        }), 500

    logging.info(f"Application initialized with config: {config.__class__.__name__}")

    return app


def setup_logging(log_level='INFO'):
    """
    Configure application logging.

    Args:
        log_level: Logging level (DEBUG, INFO, WARNING, ERROR)
    """
    logging.basicConfig(
        level=getattr(logging, log_level.upper()),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler()
        ]
    )
