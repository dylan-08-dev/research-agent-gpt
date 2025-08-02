# Security Policy

## Supported Versions

Use this section to tell people about which versions of your project are
currently being supported with security updates.

| Version | Supported          |
| ------- | ------------------ |
| 0.1.x   | :white_check_mark: |
| < 0.1   | :x:                |

## Reporting a Vulnerability

If you discover a security vulnerability within ResearchAgentGPT, please send an email to security@researchagentgpt.com. All security vulnerabilities will be promptly addressed.

Please include the following information in your report:

- **Type of issue**: Buffer overflow, SQL injection, cross-site scripting, etc.
- **Full paths of source file(s) related to the vulnerability**
- **The location of the affected source code (tag/branch/commit or direct URL)**
- **Any special configuration required to reproduce the issue**
- **Step-by-step instructions to reproduce the issue**
- **Proof-of-concept or exploit code (if possible)**
- **Impact of the issue, including how an attacker might exploit it**

This information will help us triage your report more quickly.

## Security Best Practices

When using ResearchAgentGPT:

1. **Never commit API keys** to version control
2. **Use environment variables** for sensitive configuration
3. **Keep dependencies updated** to avoid known vulnerabilities
4. **Validate all inputs** before processing
5. **Use HTTPS** for all API communications
6. **Monitor logs** for suspicious activity

## Disclosure Policy

When we receive a security bug report, we will:

1. Confirm the problem and determine the affected versions
2. Audit code to find any similar problems
3. Prepare fixes for all supported versions
4. Release new versions and publicly announce the issue

## Credits

We thank all security researchers who responsibly disclose vulnerabilities to us.
