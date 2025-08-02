#!/usr/bin/env python3
"""
Prepare ResearchAgentGPT for GitHub upload
"""

import os
import shutil
import subprocess
from pathlib import Path

def clean_generated_files():
    """Remove generated files that shouldn't be in the repository"""
    files_to_remove = [
        "ieee_medical_payment_report.md",
        "scraping_results.json",
        "payload_schema.json",
        "ReportViewer.tsx",
        "data_acquisition.log",
        "research_agent.log",
        "config.env",  # Remove actual config file with API keys
    ]
    
    for file_path in files_to_remove:
        if os.path.exists(file_path):
            os.remove(file_path)
            print(f"✅ Removed: {file_path}")

def create_github_structure():
    """Create proper GitHub repository structure"""
    
    # Copy GitHub README to main README
    if os.path.exists("README_GITHUB.md"):
        shutil.copy("README_GITHUB.md", "README.md")
        print("✅ Updated README.md for GitHub")
    
    # Create .github directory structure
    os.makedirs(".github/workflows", exist_ok=True)
    os.makedirs(".github/ISSUE_TEMPLATE", exist_ok=True)
    
    print("✅ Created GitHub directory structure")

def create_issue_templates():
    """Create GitHub issue templates"""
    
    # Bug report template
    bug_template = """---
name: Bug report
about: Create a report to help us improve
title: ''
labels: bug
assignees: ''

---

**Describe the bug**
A clear and concise description of what the bug is.

**To Reproduce**
Steps to reproduce the behavior:
1. Go to '...'
2. Click on '....'
3. Scroll down to '....'
4. See error

**Expected behavior**
A clear and concise description of what you expected to happen.

**Screenshots**
If applicable, add screenshots to help explain your problem.

**Environment (please complete the following information):**
 - OS: [e.g. macOS, Windows, Linux]
 - Python Version: [e.g. 3.9, 3.10, 3.11]
 - ResearchAgentGPT Version: [e.g. 0.1.0]

**Additional context**
Add any other context about the problem here.
"""
    
    with open(".github/ISSUE_TEMPLATE/bug_report.md", "w") as f:
        f.write(bug_template)
    
    # Feature request template
    feature_template = """---
name: Feature request
about: Suggest an idea for this project
title: ''
labels: enhancement
assignees: ''

---

**Is your feature request related to a problem? Please describe.**
A clear and concise description of what the problem is. Ex. I'm always frustrated when [...]

**Describe the solution you'd like**
A clear and concise description of what you want to happen.

**Describe alternatives you've considered**
A clear and concise description of any alternative solutions or features you've considered.

**Additional context**
Add any other context or screenshots about the feature request here.
"""
    
    with open(".github/ISSUE_TEMPLATE/feature_request.md", "w") as f:
        f.write(feature_template)
    
    print("✅ Created GitHub issue templates")

def create_pull_request_template():
    """Create GitHub pull request template"""
    
    pr_template = """## Description
Please include a summary of the change and which issue is fixed. Please also include relevant motivation and context.

Fixes # (issue)

## Type of change
Please delete options that are not relevant.

- [ ] Bug fix (non-breaking change which fixes an issue)
- [ ] New feature (non-breaking change which adds functionality)
- [ ] Breaking change (fix or feature that would cause existing functionality to not work as expected)
- [ ] This change requires a documentation update

## How Has This Been Tested?
Please describe the tests that you ran to verify your changes. Provide instructions so we can reproduce. Please also list any relevant details for your test configuration.

- [ ] Test A
- [ ] Test B

## Checklist:
- [ ] My code follows the style guidelines of this project
- [ ] I have performed a self-review of my own code
- [ ] I have commented my code, particularly in hard-to-understand areas
- [ ] I have made corresponding changes to the documentation
- [ ] My changes generate no new warnings
- [ ] I have added tests that prove my fix is effective or that my feature works
- [ ] New and existing unit tests pass locally with my changes
- [ ] Any dependent changes have been merged and published in downstream modules
"""
    
    with open(".github/PULL_REQUEST_TEMPLATE.md", "w") as f:
        f.write(pr_template)
    
    print("✅ Created GitHub pull request template")

def create_code_of_conduct():
    """Create a code of conduct file"""
    
    coc_content = """# Contributor Covenant Code of Conduct

## Our Pledge

We as members, contributors, and leaders pledge to make participation in our
community a harassment-free experience for everyone, regardless of age, body
size, visible or invisible disability, ethnicity, sex characteristics, gender
identity and expression, level of experience, education, socio-economic status,
nationality, personal appearance, race, religion, or sexual identity
and orientation.

We pledge to act and interact in ways that contribute to an open, welcoming,
diverse, inclusive, and healthy community.

## Our Standards

Examples of behavior that contributes to a positive environment for our
community include:

* Demonstrating empathy and kindness toward other people
* Being respectful of differing opinions, viewpoints, and experiences
* Giving and gracefully accepting constructive feedback
* Accepting responsibility and apologizing to those affected by our mistakes,
  and learning from the experience
* Focusing on what is best not just for us as individuals, but for the
  overall community

Examples of unacceptable behavior include:

* The use of sexualized language or imagery, and sexual attention or
  advances of any kind
* Trolling, insulting or derogatory comments, and personal or political attacks
* Public or private harassment
* Publishing others' private information, such as a physical or email
  address, without their explicit permission
* Other conduct which could reasonably be considered inappropriate in a
  professional setting

## Enforcement Responsibilities

Community leaders are responsible for clarifying and enforcing our standards of
acceptable behavior and will take appropriate and fair corrective action in
response to any behavior that they deem inappropriate, threatening, offensive,
or harmful.

Community leaders have the right and responsibility to remove, edit, or reject
comments, commits, code, wiki edits, issues, and other contributions that are
not aligned to this Code of Conduct, and will communicate reasons for moderation
decisions when appropriate.

## Scope

This Code of Conduct applies within all community spaces, and also applies when
an individual is officially representing the community in public spaces.

## Enforcement

Instances of abusive, harassing, or otherwise unacceptable behavior may be
reported to the community leaders responsible for enforcement at
[INSERT CONTACT METHOD].
All complaints will be reviewed and investigated promptly and fairly.

All community leaders are obligated to respect the privacy and security of the
reporter of any incident.

## Enforcement Guidelines

Community leaders will follow these Community Impact Guidelines in determining
the consequences for any action they deem in violation of this Code of Conduct:

### 1. Correction

**Community Impact**: Use of inappropriate language or other behavior deemed
unprofessional or unwelcome in the community.

**Consequence**: A private, written warning from community leaders, providing
clarity around the nature of the violation and an explanation of why the
behavior was inappropriate. A public apology may be requested.

### 2. Warning

**Community Impact**: A violation through a single incident or series
of actions.

**Consequence**: A warning with consequences for continued behavior. No
interaction with the people involved, including unsolicited interaction with
those enforcing the Code of Conduct, for a specified period of time. This
includes avoiding interactions in community spaces as well as external channels
like social media. Violating these terms may lead to a temporary or
permanent ban.

### 3. Temporary Ban

**Community Impact**: A serious violation of community standards, including
sustained inappropriate behavior.

**Consequence**: A temporary ban from any sort of interaction or public
communication with the community for a specified period of time. No public or
private interaction with the people involved, including unsolicited interaction
with those enforcing the Code of Conduct, is allowed during this
period. Violating these terms may lead to a permanent ban.

### 4. Permanent Ban

**Community Impact**: Demonstrating a pattern of violation of community
standards, including sustained inappropriate behavior,  harassment of an
individual, or aggression toward or disparagement of classes of individuals.

**Consequence**: A permanent ban from any sort of public interaction within
the community.

## Attribution

This Code of Conduct is adapted from the [Contributor Covenant][homepage],
version 2.0, available at
https://www.contributor-covenant.org/version/2/0/code_of_conduct.html.

Community Impact Guidelines were inspired by [Mozilla's code of conduct
enforcement ladder][Mozilla CoC].

For answers to common questions about this code of conduct, see the FAQ at
https://www.contributor-covenant.org/faq. Translations are available at
https://www.contributor-covenant.org/translations.

[homepage]: https://www.contributor-covenant.org
[Mozilla CoC]: https://github.com/mozilla/diversity
[FAQ]: https://www.contributor-covenant.org/faq
[translations]: https://www.contributor-covenant.org/translations
"""
    
    with open("CODE_OF_CONDUCT.md", "w") as f:
        f.write(coc_content)
    
    print("✅ Created Code of Conduct")

def create_security_policy():
    """Create a security policy file"""
    
    security_content = """# Security Policy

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
"""
    
    with open("SECURITY.md", "w") as f:
        f.write(security_content)
    
    print("✅ Created Security Policy")

def main():
    """Main function to prepare the project for GitHub"""
    print("🚀 Preparing ResearchAgentGPT for GitHub upload...")
    print("=" * 50)
    
    # Clean generated files
    print("\n🧹 Cleaning generated files...")
    clean_generated_files()
    
    # Create GitHub structure
    print("\n📁 Creating GitHub structure...")
    create_github_structure()
    
    # Create templates
    print("\n📝 Creating GitHub templates...")
    create_issue_templates()
    create_pull_request_template()
    
    # Create community files
    print("\n🤝 Creating community files...")
    create_code_of_conduct()
    create_security_policy()
    
    print("\n✅ GitHub preparation complete!")
    print("\n📋 Next steps:")
    print("1. Initialize git repository: git init")
    print("2. Add all files: git add .")
    print("3. Make initial commit: git commit -m 'Initial commit'")
    print("4. Create GitHub repository")
    print("5. Push to GitHub: git push -u origin main")
    print("\n🔗 GitHub repository URL: https://github.com/yourusername/research-agent-gpt")

if __name__ == "__main__":
    main() 