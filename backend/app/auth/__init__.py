"""Authentication module for Azure AD integration."""
from .azure_ad import AzureADAuth, require_auth

__all__ = ['AzureADAuth', 'require_auth']
