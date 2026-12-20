# Security Policy

## Supported Versions

Only the latest version of the application on the main branch is actively maintained and supported.

## Reporting Vulnerabilities

Security vulnerabilities should be reported privately to the repository owner rather than through public GitHub issues.

Reports should include:
- A description of the vulnerability.
- Steps to reproduce the issue.
- The potential impact of the vulnerability.
- Any suggested solutions, if available.

## Automated Security Checks

This project uses the following automated security tools:

- Bandit - Identifies potential security vulnerabilities in Python source code.
- pip-audit - Identifies known vulnerabilities in installed Python packages.

Security scans are automatically executed through GitHub Actions on pushes and pull requests.

## Vulnerability Management

Identified security issues should be reviewed and addressed before merging affected changes into the main branch.

Security checks should be rerun following any changes made to resolve vulnerabilities.

## Secure Development Practices

The following practices are used throughout development:

- Input validation.
- Automated security scanning.
- Feature-based branching.
- Code review through pull requests.
- Exclusion of sensitive information from version control.

## Continuous Improvement

Security practices should be reviewed throughout the development lifecycle. This project follows a shift-left approach to identify potential security issues as early as possible.