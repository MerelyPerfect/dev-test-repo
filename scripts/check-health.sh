#!/bin/bash
# Health check script for services

echo "Checking service health..."
echo ""

# Check backend
echo "Backend API:"
BACKEND_HEALTH=$(curl -s http://localhost:5000/health)
if [ $? -eq 0 ]; then
    echo "✓ Backend is healthy"
    echo "  Response: $BACKEND_HEALTH"
else
    echo "✗ Backend is not responding"
fi

echo ""

# Check frontend
echo "Frontend:"
FRONTEND_STATUS=$(curl -s -o /dev/null -w "%{http_code}" http://localhost:3000)
if [ "$FRONTEND_STATUS" = "200" ]; then
    echo "✓ Frontend is healthy (HTTP $FRONTEND_STATUS)"
else
    echo "✗ Frontend is not responding (HTTP $FRONTEND_STATUS)"
fi

echo ""

# Check Docker containers
echo "Docker Containers:"
docker-compose ps
