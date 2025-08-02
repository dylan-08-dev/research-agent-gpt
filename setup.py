#!/usr/bin/env python3
"""
Setup script for ResearchAgentGPT
"""

from setuptools import setup, find_packages
import os

# Read the README file
def read_readme():
    with open("README.md", "r", encoding="utf-8") as fh:
        return fh.read()

# Read requirements
def read_requirements():
    with open("requirements.txt", "r", encoding="utf-8") as fh:
        return [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="research-agent-gpt",
    version="0.1.0",
    author="ResearchAgentGPT Team",
    author_email="contact@researchagentgpt.com",
    description="IEEE-Grade Research Automation for Medical Payment Systems",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/research-agent-gpt",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Scientific/Engineering :: Information Analysis",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.9",
    install_requires=read_requirements(),
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
            "flake8>=6.0.0",
            "black>=23.0.0",
            "isort>=5.12.0",
            "bandit>=1.7.0",
            "safety>=2.3.0",
        ],
        "docs": [
            "sphinx>=6.0.0",
            "sphinx-rtd-theme>=1.2.0",
            "myst-parser>=1.0.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "research-agent-gpt=main:main",
            "rag-demo=demo:main",
            "rag-test-scraper=test_scraper:main",
            "rag-test-apis=test_api_keys:main",
        ],
    },
    include_package_data=True,
    package_data={
        "research_agent_system": [
            "*.md",
            "*.txt",
            "*.yml",
            "*.yaml",
            "config/*.env.example",
        ],
    },
    keywords=[
        "research",
        "automation",
        "ieee",
        "medical",
        "healthcare",
        "payment",
        "llm",
        "ollama",
        "scraping",
        "academic",
        "papers",
        "reports",
    ],
    project_urls={
        "Bug Reports": "https://github.com/yourusername/research-agent-gpt/issues",
        "Source": "https://github.com/yourusername/research-agent-gpt",
        "Documentation": "https://github.com/yourusername/research-agent-gpt#readme",
        "IEEE": "https://www.ieee.org/",
        "Ollama": "https://ollama.ai/",
    },
) 