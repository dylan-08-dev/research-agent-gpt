# Contributing to ResearchAgentGPT

Thank you for your interest in contributing to ResearchAgentGPT! This document provides guidelines for contributing to this IEEE-grade research automation system.

## 🎯 Project Overview

ResearchAgentGPT is an open-source LLM pipeline for producing IEEE-grade comparative research reports on medical payment systems across the USA, China, and Canada.

## 🚀 Quick Start for Contributors

### Prerequisites
- Python 3.9+
- Ollama (for local LLM processing)
- Git

### Setup Development Environment
```bash
# Clone the repository
git clone https://github.com/yourusername/research-agent-gpt.git
cd research-agent-gpt

# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers
python -m playwright install

# Copy configuration template
cp config.env.example config.env
```

## 📋 Contribution Guidelines

### Code Style
- Follow PEP 8 style guidelines
- Use type hints for function parameters and return values
- Add docstrings to all functions and classes
- Keep functions focused and under 50 lines when possible

### Commit Messages
Use conventional commit format:
```
feat: add new PubMed API integration
fix: resolve IEEE API rate limiting issue
docs: update API setup guide
test: add unit tests for scraper module
```

### Pull Request Process
1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Make your changes
4. Add tests if applicable
5. Update documentation
6. Commit your changes with descriptive messages
7. Push to your fork and submit a pull request

## 🔧 Development Areas

### High Priority
- **API Integration**: Improve PubMed, IEEE, and Google API integrations
- **Error Handling**: Enhance error handling and recovery mechanisms
- **Testing**: Add comprehensive unit and integration tests
- **Documentation**: Improve code documentation and user guides

### Medium Priority
- **Performance**: Optimize scraping speed and efficiency
- **Data Quality**: Enhance content filtering and relevance scoring
- **UI/UX**: Improve React frontend and report visualization
- **Internationalization**: Add support for multiple languages

### Low Priority
- **Additional APIs**: Integrate more academic databases
- **Advanced Analytics**: Add statistical analysis capabilities
- **Deployment**: Create Docker containers and deployment scripts

## 🧪 Testing

### Running Tests
```bash
# Run all tests
python -m pytest tests/

# Run specific test file
python -m pytest tests/test_scraper.py

# Run with coverage
python -m pytest --cov=research_agent_system tests/
```

### Test Structure
```
tests/
├── test_scraper.py          # Data acquisition tests
├── test_main.py             # Main pipeline tests
├── test_api_keys.py         # API integration tests
└── test_utils.py            # Utility function tests
```

## 📚 Documentation

### Code Documentation
- All functions should have docstrings
- Use Google-style docstrings
- Include type hints
- Add examples for complex functions

### User Documentation
- Keep README.md up to date
- Update API_SETUP_GUIDE.md when APIs change
- Add troubleshooting guides for common issues

## 🐛 Bug Reports

When reporting bugs, please include:
1. **Environment**: OS, Python version, dependencies
2. **Steps to reproduce**: Clear, step-by-step instructions
3. **Expected behavior**: What you expected to happen
4. **Actual behavior**: What actually happened
5. **Error messages**: Full error traceback
6. **Screenshots**: If applicable

## 💡 Feature Requests

When requesting features, please include:
1. **Problem description**: What problem does this solve?
2. **Proposed solution**: How should it work?
3. **Use cases**: Who would benefit from this?
4. **Implementation ideas**: Any technical suggestions?

## 🔒 Security

### Reporting Security Issues
- **DO NOT** create public issues for security vulnerabilities
- Email security issues to: security@researchagentgpt.com
- Include detailed description and reproduction steps
- Allow time for response before public disclosure

### Security Guidelines
- Never commit API keys or sensitive data
- Use environment variables for configuration
- Validate all user inputs
- Follow OWASP security guidelines

## 📊 Performance Guidelines

### Code Performance
- Use async/await for I/O operations
- Implement proper caching strategies
- Optimize database queries
- Monitor memory usage

### API Usage
- Respect rate limits
- Implement exponential backoff
- Cache responses when appropriate
- Use connection pooling

## 🌍 Internationalization

### Language Support
- Support for English, Chinese, and French
- Unicode handling for international content
- Localized error messages
- Cultural considerations in content processing

## 📈 Metrics and Monitoring

### Key Metrics
- API response times
- Scraping success rates
- Report generation time
- Error rates and types

### Monitoring
- Log all API calls and responses
- Track performance metrics
- Monitor error rates
- Alert on failures

## 🤝 Community Guidelines

### Code of Conduct
- Be respectful and inclusive
- Help newcomers
- Provide constructive feedback
- Follow project conventions

### Communication
- Use GitHub issues for discussions
- Join our Discord/Slack for real-time chat
- Attend community calls
- Share your use cases and success stories

## 📝 License

By contributing to ResearchAgentGPT, you agree that your contributions will be licensed under the MIT License.

## 🙏 Acknowledgments

Thank you for contributing to ResearchAgentGPT! Your contributions help advance research automation and make academic research more accessible.

---

For questions about contributing, please open an issue or contact the maintainers. 