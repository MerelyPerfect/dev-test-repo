"""
Azure AD authentication module.
Provides JWT token validation and authentication decorators.
"""
import logging
from functools import wraps
from typing import Optional, Dict, Any
import jwt
import requests
from flask import request, jsonify, g
from jwt import PyJWKClient
from app.config import get_config

logger = logging.getLogger(__name__)
config = get_config()


class AzureADAuth:
    """Azure AD authentication handler."""

    def __init__(self):
        self.tenant_id = config.AZURE_AD_TENANT_ID
        self.client_id = config.AZURE_AD_CLIENT_ID
        self.authority = config.AZURE_AD_AUTHORITY

        # JWKS endpoint for token validation
        self.jwks_uri = f"https://login.microsoftonline.com/{self.tenant_id}/discovery/v2.0/keys"
        self.jwks_client = PyJWKClient(self.jwks_uri)

        # Token issuer
        self.issuer = f"https://login.microsoftonline.com/{self.tenant_id}/v2.0"

    def validate_token(self, token: str) -> Optional[Dict[str, Any]]:
        """
        Validate Azure AD JWT token.

        Args:
            token: JWT token string

        Returns:
            Decoded token payload if valid, None otherwise
        """
        try:
            # Get signing key from JWKS
            signing_key = self.jwks_client.get_signing_key_from_jwt(token)

            # Decode and validate token
            payload = jwt.decode(
                token,
                signing_key.key,
                algorithms=["RS256"],
                audience=self.client_id,
                issuer=self.issuer,
                options={
                    "verify_signature": True,
                    "verify_exp": True,
                    "verify_aud": True,
                    "verify_iss": True
                }
            )

            logger.info(f"Token validated successfully for user: {payload.get('preferred_username', 'unknown')}")
            return payload

        except jwt.ExpiredSignatureError:
            logger.warning("Token validation failed: Token has expired")
            return None
        except jwt.InvalidAudienceError:
            logger.warning("Token validation failed: Invalid audience")
            return None
        except jwt.InvalidIssuerError:
            logger.warning("Token validation failed: Invalid issuer")
            return None
        except Exception as e:
            logger.error(f"Token validation failed: {str(e)}")
            return None

    def get_token_from_request(self) -> Optional[str]:
        """
        Extract bearer token from request headers.

        Returns:
            Token string if present, None otherwise
        """
        auth_header = request.headers.get('Authorization')
        if not auth_header:
            return None

        parts = auth_header.split()
        if len(parts) != 2 or parts[0].lower() != 'bearer':
            return None

        return parts[1]


# Global auth instance
azure_ad_auth = AzureADAuth()


def require_auth(f):
    """
    Decorator to require Azure AD authentication for endpoints.

    Usage:
        @app.route('/protected')
        @require_auth
        def protected_route():
            user = g.user
            return jsonify({'message': f'Hello {user["preferred_username"]}'})
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        token = azure_ad_auth.get_token_from_request()

        if not token:
            return jsonify({
                'error': 'unauthorized',
                'message': 'No authentication token provided'
            }), 401

        payload = azure_ad_auth.validate_token(token)

        if not payload:
            return jsonify({
                'error': 'unauthorized',
                'message': 'Invalid or expired token'
            }), 401

        # Store user info in Flask's g object for access in route handlers
        g.user = payload

        return f(*args, **kwargs)

    return decorated_function
