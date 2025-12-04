#!/bin/bash
# Setup script for first-time installation

set -e

echo "====================================="
echo "Daily Inspiration Hub - Setup Script"
echo "====================================="
echo ""

# Check prerequisites
echo "Checking prerequisites..."

if ! command -v docker &> /dev/null; then
    echo "✗ Docker is not installed"
    exit 1
fi
echo "✓ Docker is installed"

if ! command -v docker-compose &> /dev/null; then
    echo "✗ Docker Compose is not installed"
    exit 1
fi
echo "✓ Docker Compose is installed"

echo ""

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "Creating .env file from template..."
    cp .env.example .env
    echo "✓ .env file created"
    echo ""
    echo "⚠ IMPORTANT: Edit .env file and add your Azure AD credentials!"
    echo ""
else
    echo "✓ .env file already exists"
fi

# Generate secret key if not set
if grep -q "your-secret-key-change-this" .env; then
    echo "Generating Flask secret key..."
    SECRET=$(python3 -c "import secrets; print(secrets.token_urlsafe(32))")
    if [[ "$OSTYPE" == "darwin"* ]]; then
        sed -i '' "s/FLASK_SECRET_KEY=.*/FLASK_SECRET_KEY=$SECRET/" .env
    else
        sed -i "s/FLASK_SECRET_KEY=.*/FLASK_SECRET_KEY=$SECRET/" .env
    fi
    echo "✓ Secret key generated"
fi

echo ""
echo "====================================="
echo "Setup Complete!"
echo "====================================="
echo ""
echo "Next steps:"
echo "1. Edit .env file and add your Azure AD credentials"
echo "2. Run: docker-compose up --build"
echo "3. Access the application at http://localhost:3000"
echo ""
