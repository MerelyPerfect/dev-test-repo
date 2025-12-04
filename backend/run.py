"""
Application entry point.
Runs the Flask application server.
"""
import os
from app import create_app

# Create application instance
app = create_app(os.getenv('FLASK_ENV', 'production'))

if __name__ == '__main__':
    # Development server
    # In production, use gunicorn: gunicorn -w 4 -b 0.0.0.0:5000 run:app
    app.run(
        host='0.0.0.0',
        port=int(os.getenv('PORT', 5000)),
        debug=os.getenv('FLASK_ENV') == 'development'
    )
