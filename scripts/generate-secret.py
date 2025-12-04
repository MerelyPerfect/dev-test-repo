#!/usr/bin/env python3
"""
Generate secure random secrets for application configuration.
"""
import secrets
import sys


def generate_secret(length=32):
    """Generate a secure random secret."""
    return secrets.token_urlsafe(length)


if __name__ == "__main__":
    length = int(sys.argv[1]) if len(sys.argv) > 1 else 32
    print(f"Generated secret key (length {length}):")
    print(generate_secret(length))
    print("\nAdd this to your .env file as FLASK_SECRET_KEY")
