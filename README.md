# 🔬 ResearchAgentGPT

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![IEEE](https://img.shields.io/badge/IEEE-Grade%20Research-orange.svg)](https://www.ieee.org/)
[![Ollama](https://img.shields.io/badge/Ollama-Local%20LLM-purple.svg)](https://ollama.ai/)

> **IEEE-Grade Research Automation for Medical Payment Systems**

An open-source LLM pipeline that produces comprehensive, reproducible, and citation-rich research reports on medical payment systems across the USA, China, and Canada.

## 🌟 Features

- **🤖 AI-Powered Research**: Local LLM processing with Ollama
- **🌐 Multi-Source Scraping**: PubMed, IEEE Xplore, Google Custom Search APIs
- **📊 IEEE-Grade Reports**: 13-section academic reports with proper citations
- **⚡ Async Processing**: High-performance web scraping with Playwright
- **🔍 Government Data**: Real-time scraping of healthcare policy documents
- **📱 React Frontend**: Interactive report viewer with collapsible sections
- **🔒 Secure**: Environment-based API key management
- **🌍 Multi-Country**: USA, China, and Canada comparative analysis

## 🚀 Quick Start

### Prerequisites
```bash
# Install Python 3.9+
python --version

# Install Ollama
curl -fsSL https://ollama.ai/install.sh | sh

# Start Ollama and pull models
ollama serve
ollama pull llama2-7b-instruct llama2-13b-chat
```

### Installation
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

### Basic Usage
```bash
# Demo mode (no API keys needed)
python demo.py

# Full research pipeline (requires API keys)
python main.py

# Test scraper functionality
python test_scraper.py
```

## 📋 Research Pipeline

### 13-Phase Research Process
1. **Literature Collection** - Multi-source data acquisition
2. **Introduction & Literature Review** - Academic context and survey
3. **Methodology** - Research design and data collection
4. **Definitions** - Key term definitions with citations
5. **Insurance Comparison** - Public vs private analysis
6. **Payment Methods** - Traditional vs non-traditional
7. **Rural vs Urban** - Geographic disparity analysis
8. **Conflicts Analysis** - Stakeholder conflict identification
9. **Problems Analysis** - Systemic issue identification
10. **AI Solutions** - Technology solution comparison
11. **Recommendations** - Actionable policy recommendations
12. **Validation** - Quality assurance checklist
13. **References** - IEEE-style bibliography

## 🔧 Configuration

### API Keys Setup
```bash
# Edit configuration
nano config.env

# Add your API keys
PUBMED_API_KEY=your_pubmed_api_key_here
IEEE_API_KEY=your_ieee_api_key_here
GOOGLE_API_KEY=your_google_api_key_here
GOOGLE_SEARCH_ENGINE_ID=your_search_engine_id_here
```

### Test Your Setup
```bash
# Test API keys
python test_api_keys.py

# Test scraper functionality
python test_scraper.py
```

## 📊 Output Examples

### Generated Reports
- **IEEE-Compliant Markdown**: Complete 13-section research reports
- **JSON Data Schemas**: Structured data for API integration
- **React Components**: Interactive web-based report viewer
- **Citation Lists**: Proper IEEE-style references

### Sample Report Structure
```
# IEEE Medical Payment Systems Research Report

## I. Introduction
[2-3 paragraphs framing scope and research questions]

## II. Literature Review
[Survey of peer-reviewed studies with bracketed citations]

## III. Methodology
[Structured IEEE section with subheadings A-E]

## IV. Definitions
[Numbered list of key terms with citations]

## V. Insurance Comparison
[Markdown table with country comparisons]

## VI. Payment Methods
[Country-specific traditional vs non-traditional analysis]

## VII. Rural vs Urban Analysis
[Geographic disparity analysis with citations]

## VIII. Conflicts Analysis
[Stakeholder conflict identification]

## IX. Problems Analysis
[Systemic problem identification with statistics]

## X. AI Solutions
[Technology solution comparison table]

## XI. Recommendations
[5-7 numbered recommendations]

## XII. Validation Checklist
[Quality assurance checklist]

## XIII. References
[Complete IEEE-style reference list]
```

## 🛠️ Technology Stack

### Core Technologies
- **Python 3.9+**: Main programming language
- **Ollama**: Local LLM processing
- **Playwright**: Browser automation
- **PyMuPDF**: PDF document processing
- **BeautifulSoup**: HTML parsing
- **Redis**: Caching and session management
- **aiohttp**: Async HTTP client

### APIs and Services
- **PubMed API**: Academic medical literature
- **IEEE Xplore API**: Technical papers and proceedings
- **Google Custom Search API**: Government document discovery
- **Government Websites**: Direct scraping of policy documents

### Frontend
- **React**: Interactive report viewer
- **Tailwind CSS**: Modern styling
- **TypeScript**: Type-safe development

## 📈 Performance

### Scraping Capabilities
- **Concurrent Processing**: Async/await for high performance
- **Rate Limiting**: Respectful scraping with delays
- **Caching**: Redis with 24-hour TTL
- **Error Recovery**: Graceful failure handling
- **Content Deduplication**: Automatic duplicate removal

### Research Quality
- **IEEE Compliance**: Proper academic formatting
- **Citation Management**: Bracketed citations throughout
- **Quality Validation**: Automated checklist verification
- **Reproducibility**: Detailed methodology documentation

## 🔍 Research Focus Areas

### Medical Payment Systems
- **Traditional vs Non-Traditional**: Fee-for-service vs value-based
- **Public vs Private**: Insurance system comparisons
- **Geographic Disparities**: Rural vs urban healthcare access
- **Technology Adoption**: Digital payment innovations
- **Policy Analysis**: Government healthcare regulations

### Cross-Country Analysis
- **USA**: Medicare, Medicaid, private insurance systems
- **China**: Digital payment transformation, WeChat Pay integration
- **Canada**: Provincial health systems, single-payer models

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details.

### Development Setup
```bash
# Fork and clone
git clone https://github.com/yourusername/research-agent-gpt.git
cd research-agent-gpt

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install development dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt

# Run tests
python -m pytest tests/
```

### Code Style
- Follow PEP 8 guidelines
- Use type hints
- Add comprehensive docstrings
- Write unit tests for new features

## 📚 Documentation

- **[API Setup Guide](API_SETUP_GUIDE.md)**: Complete API key configuration
- **[Contributing Guide](CONTRIBUTING.md)**: Development guidelines
- **[Changelog](CHANGELOG.md)**: Version history and updates
- **[Demo Guide](README.md)**: Detailed usage instructions

## 🐛 Troubleshooting

### Common Issues
1. **Ollama not running**: `ollama serve`
2. **API key errors**: Check `config.env` configuration
3. **Playwright issues**: `python -m playwright install`
4. **Redis connection**: Ensure Redis server is running

### Getting Help
- 📖 [Documentation](README.md)
- 🐛 [Issues](https://github.com/yourusername/research-agent-gpt/issues)
- 💬 [Discussions](https://github.com/yourusername/research-agent-gpt/discussions)

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Ollama Team**: For the excellent local LLM framework
- **IEEE**: For academic formatting standards
- **Research Community**: For healthcare payment insights
- **Open Source Contributors**: For making this project possible

## 🌟 Star History

[![Star History Chart](https://api.star-history.com/svg?repos=yourusername/research-agent-gpt&type=Date)](https://star-history.com/#yourusername/research-agent-gpt&Date)

## 📊 Project Statistics

![GitHub stats](https://github-readme-stats.vercel.app/api?username=yourusername&repo=research-agent-gpt&show_icons=true&theme=radical)

---

**Made with ❤️ for the research community**

[![IEEE](https://img.shields.io/badge/IEEE-Research%20Automation-orange.svg)](https://www.ieee.org/)
[![Open Source](https://img.shields.io/badge/Open%20Source-Yes-green.svg)](https://opensource.org/)
[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/) 