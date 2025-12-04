# Security Policy

## Security Features

### Authentication & Authorization

- **Azure AD Integration**: Industry-standard OAuth 2.0 / OpenID Connect
- **JWT Validation**: Full token validation including signature, expiry, audience, and issuer
- **Token Refresh**: Automatic token renewal through MSAL
- **Secure Storage**: Tokens stored in sessionStorage (not localStorage)

### API Security

- **Rate Limiting**: 60 requests/minute per IP (configurable)
- **CORS**: Strict origin validation
- **Input Validation**: Request sanitization and validation
- **Security Headers**:
  - X-Content-Type-Options: nosniff
  - X-Frame-Options: DENY
  - X-XSS-Protection: 1; mode=block
  - Strict-Transport-Security (HSTS)
  - Content-Security-Policy (CSP)

### Infrastructure Security

- **Non-root Containers**: All containers run as non-root users
- **Minimal Base Images**: Alpine Linux for smaller attack surface
- **Secret Management**: Environment-based secrets (never in code)
- **Health Checks**: Automated health monitoring
- **Logging**: Comprehensive logging without sensitive data

### Data Protection

- **No Persistent Data**: Application is stateless
- **HTTPS Only**: TLS 1.2+ required in production
- **Token Encryption**: Azure AD handles token encryption
- **No Password Storage**: Authentication delegated to Azure AD

## Security Best Practices

### For Deployment

1. **Use Strong Secrets**:
   ```bash
   python -c "import secrets; print(secrets.token_urlsafe(32))"
   ```

2. **Configure Firewall**:
   - Only expose necessary ports (80, 443)
   - Use security groups to restrict access
   - Implement Web Application Firewall (WAF)

3. **Enable HTTPS**:
   - Use valid SSL/TLS certificates
   - Configure HSTS with long max-age
   - Disable insecure protocols (TLS 1.0, 1.1)

4. **Monitor & Alert**:
   - Set up log monitoring
   - Configure rate limit alerts
   - Monitor failed authentication attempts
   - Track API error rates

5. **Regular Updates**:
   - Keep dependencies updated
   - Monitor security advisories
   - Apply patches promptly

### For Development

1. **Never Commit Secrets**:
   - Use .env files (git-ignored)
   - Use secret managers in production
   - Rotate secrets regularly

2. **Validate Input**:
   - Sanitize all user input
   - Validate data types and formats
   - Implement size limits

3. **Error Handling**:
   - Don't expose stack traces to users
   - Log errors securely
   - Use generic error messages

4. **Code Review**:
   - Review security-critical changes
   - Use automated security scanning
   - Follow OWASP guidelines

## Vulnerability Reporting

If you discover a security vulnerability, please email: security@yourdomain.com

**Do not** create public issues for security vulnerabilities.

### What to Include

- Description of the vulnerability
- Steps to reproduce
- Potential impact
- Suggested fix (if any)

### Response Timeline

- **24 hours**: Initial response
- **7 days**: Status update and timeline
- **30 days**: Fix deployed (target)

## Security Checklist

### Before Production

- [ ] All secrets are environment variables
- [ ] HTTPS configured with valid certificates
- [ ] HSTS header enabled
- [ ] CSP headers configured
- [ ] Rate limiting enabled
- [ ] CORS properly configured
- [ ] Error messages don't leak info
- [ ] Logging doesn't include secrets
- [ ] Dependencies are up to date
- [ ] Security scanning completed
- [ ] Azure AD redirect URIs updated
- [ ] Container images scanned
- [ ] Health checks working
- [ ] Monitoring configured
- [ ] Backup procedures in place

### Regular Maintenance

- [ ] Weekly dependency updates
- [ ] Monthly security reviews
- [ ] Quarterly penetration testing
- [ ] Log review for suspicious activity
- [ ] Certificate expiration monitoring

## Compliance

This application implements security controls aligned with:

- OWASP Top 10
- NIST Cybersecurity Framework
- CIS Docker Benchmark
- Microsoft Security Best Practices

## Contact

For security concerns: security@yourdomain.com
