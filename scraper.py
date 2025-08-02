#!/usr/bin/env python3
"""
Data Acquisition & Scraping Module for ResearchAgentGPT
IEEE-Grade Research Content Collection
"""

import asyncio
import aiohttp
import json
import logging
import re
import time
from pathlib import Path
from typing import Dict, List, Optional, Any, Set
from urllib.parse import urljoin, urlparse
from dataclasses import dataclass
from playwright.async_api import async_playwright, Browser, Page
import fitz  # PyMuPDF
from bs4 import BeautifulSoup
import xml.etree.ElementTree as ET
from datetime import datetime
import hashlib

@dataclass
class ScrapedDocument:
    """Represents a scraped document with metadata"""
    title: str
    authors: List[str]
    journal: str
    year: str
    doi: str
    url: str
    abstract: str
    content: str
    source: str  # 'pubmed', 'ieee', 'government', 'hospital'
    country: str
    keywords: List[str]
    pdf_url: Optional[str] = None
    citation_count: int = 0

class DataAcquisitionModule:
    """
    Comprehensive data acquisition and scraping module for IEEE-grade research
    """
    
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.logger = self._setup_logging()
        self.session = None
        self.browser = None
        self.page = None
        
        # API Keys and endpoints
        self.pubmed_api_key = config.get('pubmed_api_key', '')
        self.ieee_api_key = config.get('ieee_api_key', '')
        
        # Search parameters
        self.keywords = [
            "underpayment", "claim denial", "payment delay", 
            "healthcare billing", "insurance denial", "payment processing",
            "medical payment systems", "reimbursement delays"
        ]
        
        # Country-specific keywords
        self.country_keywords = {
            "USA": ["medicare", "medicaid", "healthcare billing", "insurance claim"],
            "China": ["医院支付", "医保拒付", "医疗费用", "支付延迟"],
            "Canada": ["healthcare payment", "provincial health", "medical billing"]
        }
        
        # Seed URLs for government/hospital websites
        self.seed_urls = {
            "USA": [
                "https://www.cms.gov/",
                "https://www.hhs.gov/",
                "https://www.healthcare.gov/",
                "https://www.medicare.gov/"
            ],
            "China": [
                "http://www.nhc.gov.cn/",
                "http://www.nhsa.gov.cn/",
                "http://www.mohrss.gov.cn/"
            ],
            "Canada": [
                "https://www.canada.ca/en/health-canada.html",
                "https://www.cihi.ca/",
                "https://www.hc-sc.gc.ca/"
            ]
        }
        
        # Collected documents
        self.documents: List[ScrapedDocument] = []
        self.visited_urls: Set[str] = set()
        
    def _setup_logging(self) -> logging.Logger:
        """Setup logging configuration"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('data_acquisition.log'),
                logging.StreamHandler()
            ]
        )
        return logging.getLogger(__name__)
    
    async def __aenter__(self):
        """Async context manager entry"""
        self.session = aiohttp.ClientSession()
        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.launch(headless=True)
        self.page = await self.browser.new_page()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit"""
        if self.session:
            await self.session.close()
        if self.browser:
            await self.browser.close()
        if self.playwright:
            await self.playwright.stop()
    
    async def collect_all_data(self) -> List[ScrapedDocument]:
        """
        Main data collection pipeline
        """
        self.logger.info("Starting comprehensive data acquisition pipeline")
        
        try:
            # 1. API Harvesting (Peer-Reviewed Articles)
            await self._harvest_pubmed_articles()
            await self._harvest_ieee_articles()
            
            # 2. Government/Hospital Website Scraping
            await self._scrape_government_sites()
            await self._scrape_hospital_sites()
            
            # 3. Content Processing
            await self._process_and_normalize_content()
            
            self.logger.info(f"Data acquisition completed. Collected {len(self.documents)} documents")
            return self.documents
            
        except Exception as e:
            self.logger.error(f"Data acquisition failed: {e}")
            raise
    
    async def _harvest_pubmed_articles(self):
        """Harvest articles from PubMed using E-utilities API"""
        self.logger.info("Harvesting PubMed articles")
        
        # PubMed E-utilities API endpoints
        search_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
        fetch_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
        summary_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi"
        
        # Build search query
        query_terms = " OR ".join([f'"{term}"' for term in self.keywords])
        search_params = {
            'db': 'pubmed',
            'term': query_terms,
            'retmax': 500,
            'retmode': 'json',
            'datetype': 'pdat',
            'mindate': '2015',
            'maxdate': '2025',
            'reldate': '0',
            'api_key': self.pubmed_api_key
        }
        
        try:
            # Search for article IDs
            async with self.session.get(search_url, params=search_params) as response:
                if response.status == 200:
                    search_data = await response.json()
                    id_list = search_data.get('esearchresult', {}).get('idlist', [])
                    
                    self.logger.info(f"Found {len(id_list)} PubMed articles")
                    
                    # Fetch article summaries in batches
                    batch_size = 20
                    for i in range(0, len(id_list), batch_size):
                        batch_ids = id_list[i:i + batch_size]
                        
                        summary_params = {
                            'db': 'pubmed',
                            'id': ','.join(batch_ids),
                            'retmode': 'json',
                            'api_key': self.pubmed_api_key
                        }
                        
                        async with self.session.get(summary_url, params=summary_params) as summary_response:
                            if summary_response.status == 200:
                                summary_data = await summary_response.json()
                                await self._process_pubmed_summaries(summary_data)
                        
                        # Respect API rate limits
                        await asyncio.sleep(0.1)
                        
        except Exception as e:
            self.logger.error(f"PubMed harvesting failed: {e}")
    
    async def _process_pubmed_summaries(self, summary_data: Dict):
        """Process PubMed article summaries"""
        articles = summary_data.get('result', {})
        
        for pmid, article_data in articles.items():
            if pmid == 'uids':
                continue
                
            try:
                # Extract article information
                title = article_data.get('title', '')
                abstract = article_data.get('abstract', '')
                authors = article_data.get('authors', [])
                journal = article_data.get('fulljournalname', '')
                pubdate = article_data.get('pubdate', '')
                doi = article_data.get('elocationid', '')
                
                # Extract year from publication date
                year_match = re.search(r'(\d{4})', pubdate)
                year = year_match.group(1) if year_match else '2023'
                
                # Determine country focus
                country = self._determine_country_focus(title, abstract)
                
                if title and abstract:  # Only add if we have meaningful content
                    document = ScrapedDocument(
                        title=title,
                        authors=authors,
                        journal=journal,
                        year=year,
                        doi=doi,
                        url=f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/",
                        abstract=abstract,
                        content=abstract,  # For PubMed, abstract is the main content
                        source='pubmed',
                        country=country,
                        keywords=self._extract_keywords(title, abstract)
                    )
                    
                    self.documents.append(document)
                    
            except Exception as e:
                self.logger.error(f"Error processing PubMed article {pmid}: {e}")
                continue
    
    async def _harvest_ieee_articles(self):
        """Harvest articles from IEEE Xplore using REST API"""
        self.logger.info("Harvesting IEEE Xplore articles")
        
        if not self.ieee_api_key:
            self.logger.warning("IEEE API key not provided, skipping IEEE harvesting")
            return
        
        # IEEE Xplore API endpoint
        ieee_url = "http://ieeexplore.ieee.org/rest/search"
        
        # Build search query
        query_terms = " OR ".join(self.keywords)
        
        search_params = {
            'querytext': query_terms,
            'ranges': '2015_2025_Year',
            'returnFacets': 'ALL',
            'returnType': 'SEARCH',
            'highlight': 'true',
            'refinements': 'ContentType:Journals,ContentType:Conferences',
            'pageNumber': 1,
            'rowsPerPage': 200
        }
        
        headers = {
            'Accept': 'application/json',
            'X-API-Key': self.ieee_api_key
        }
        
        try:
            async with self.session.get(ieee_url, params=search_params, headers=headers) as response:
                if response.status == 200:
                    ieee_data = await response.json()
                    await self._process_ieee_articles(ieee_data)
                else:
                    self.logger.error(f"IEEE API error: {response.status}")
                    
        except Exception as e:
            self.logger.error(f"IEEE harvesting failed: {e}")
    
    async def _process_ieee_articles(self, ieee_data: Dict):
        """Process IEEE Xplore articles"""
        articles = ieee_data.get('records', [])
        
        for article in articles:
            try:
                title = article.get('articleTitle', '')
                abstract = article.get('abstract', '')
                authors = [author.get('preferredName', '') for author in article.get('authors', {}).get('authors', [])]
                journal = article.get('publicationTitle', '')
                year = article.get('publicationYear', '2023')
                doi = article.get('doi', '')
                pdf_url = article.get('pdfLink', '')
                
                # Determine country focus
                country = self._determine_country_focus(title, abstract)
                
                if title and abstract:
                    document = ScrapedDocument(
                        title=title,
                        authors=authors,
                        journal=journal,
                        year=str(year),
                        doi=doi,
                        url=article.get('articleLink', ''),
                        abstract=abstract,
                        content=abstract,
                        source='ieee',
                        country=country,
                        keywords=self._extract_keywords(title, abstract),
                        pdf_url=pdf_url
                    )
                    
                    self.documents.append(document)
                    
            except Exception as e:
                self.logger.error(f"Error processing IEEE article: {e}")
                continue
    
    async def _scrape_government_sites(self):
        """Scrape government healthcare websites"""
        self.logger.info("Scraping government healthcare websites")
        
        for country, urls in self.seed_urls.items():
            for url in urls:
                try:
                    await self._scrape_single_site(url, country, 'government')
                    await asyncio.sleep(1)  # Respect robots.txt
                except Exception as e:
                    self.logger.error(f"Error scraping {url}: {e}")
                    continue
    
    async def _scrape_hospital_sites(self):
        """Scrape hospital/clinic websites using Google search results"""
        self.logger.info("Scraping hospital/clinic websites")
        
        # Google search queries for each country
        search_queries = {
            "USA": [
                "site:.gov hospital payment policy USA",
                "site:.gov medical billing policy",
                "site:.gov healthcare payment delays"
            ],
            "China": [
                "site:.gov.cn 医院 支付 延迟 支付 拒付",
                "site:.gov.cn 医疗 费用 政策"
            ],
            "Canada": [
                "site:.gc.ca hôpital paiement retards paiements",
                "site:.gc.ca hospital payment policy Canada"
            ]
        }
        
        for country, queries in search_queries.items():
            for query in queries:
                try:
                    # Use Google search to find relevant sites
                    search_results = await self._google_search(query)
                    
                    for result_url in search_results[:10]:  # Limit to top 10 results
                        if result_url not in self.visited_urls:
                            await self._scrape_single_site(result_url, country, 'hospital')
                            self.visited_urls.add(result_url)
                            await asyncio.sleep(1)
                            
                except Exception as e:
                    self.logger.error(f"Error searching/scraping for query '{query}': {e}")
                    continue
    
    async def _google_search(self, query: str) -> List[str]:
        """Perform Google search and extract URLs"""
        # Note: This is a simplified version. In production, you'd use Google Custom Search API
        # or a service like SerpAPI for proper Google search results
        
        search_url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
        
        try:
            await self.page.goto(search_url)
            await self.page.wait_for_load_state('networkidle')
            
            # Extract search result URLs
            links = await self.page.query_selector_all('a[href^="http"]')
            urls = []
            
            for link in links:
                href = await link.get_attribute('href')
                if href and not any(exclude in href for exclude in ['google.com', 'youtube.com', 'facebook.com']):
                    urls.append(href)
            
            return urls[:10]  # Return top 10 results
            
        except Exception as e:
            self.logger.error(f"Google search failed: {e}")
            return []
    
    async def _scrape_single_site(self, url: str, country: str, source_type: str):
        """Scrape a single website for relevant content"""
        try:
            await self.page.goto(url, wait_until='networkidle')
            
            # Extract all links
            links = await self.page.query_selector_all('a[href]')
            
            for link in links:
                href = await link.get_attribute('href')
                if not href:
                    continue
                
                full_url = urljoin(url, href)
                
                # Check if it's a relevant link
                if self._is_relevant_link(full_url):
                    try:
                        await self._extract_content_from_url(full_url, country, source_type)
                    except Exception as e:
                        self.logger.error(f"Error extracting content from {full_url}: {e}")
                        continue
            
            # Also extract content from the main page
            await self._extract_content_from_url(url, country, source_type)
            
        except Exception as e:
            self.logger.error(f"Error scraping {url}: {e}")
    
    def _is_relevant_link(self, url: str) -> bool:
        """Check if a URL is relevant for our research"""
        relevant_patterns = [
            r'\.pdf$',
            r'policy',
            r'report',
            r'blog',
            r'payment',
            r'billing',
            r'healthcare',
            r'medical'
        ]
        
        url_lower = url.lower()
        return any(re.search(pattern, url_lower) for pattern in relevant_patterns)
    
    async def _extract_content_from_url(self, url: str, country: str, source_type: str):
        """Extract content from a URL"""
        try:
            await self.page.goto(url, wait_until='networkidle')
            
            # Get page content
            title = await self.page.title()
            content = await self.page.content()
            
            # Parse with BeautifulSoup
            soup = BeautifulSoup(content, 'html.parser')
            
            # Extract text content
            text_content = soup.get_text(separator=' ', strip=True)
            
            # Extract PDF links
            pdf_links = soup.find_all('a', href=re.compile(r'\.pdf$'))
            
            # Check if content is relevant
            if self._is_relevant_content(text_content):
                document = ScrapedDocument(
                    title=title,
                    authors=[],  # Government documents typically don't have authors
                    journal=f"{source_type.capitalize()} Website",
                    year=str(datetime.now().year),
                    doi="",
                    url=url,
                    abstract=text_content[:500] + "..." if len(text_content) > 500 else text_content,
                    content=text_content,
                    source=source_type,
                    country=country,
                    keywords=self._extract_keywords(title, text_content),
                    pdf_url=pdf_links[0]['href'] if pdf_links else None
                )
                
                self.documents.append(document)
                
        except Exception as e:
            self.logger.error(f"Error extracting content from {url}: {e}")
    
    def _is_relevant_content(self, content: str) -> bool:
        """Check if content is relevant to our research"""
        relevant_terms = [
            'payment', 'billing', 'healthcare', 'medical', 'insurance',
            'claim', 'denial', 'delay', 'underpayment', 'reimbursement'
        ]
        
        content_lower = content.lower()
        return any(term in content_lower for term in relevant_terms)
    
    def _determine_country_focus(self, title: str, content: str) -> str:
        """Determine the country focus of a document"""
        text = f"{title} {content}".lower()
        
        country_indicators = {
            "USA": ["united states", "us", "usa", "american", "medicare", "medicaid"],
            "China": ["china", "chinese", "中国", "医院", "医保"],
            "Canada": ["canada", "canadian", "provincial", "ontario", "quebec"]
        }
        
        for country, indicators in country_indicators.items():
            if any(indicator in text for indicator in indicators):
                return country
        
        return "Multiple"  # Default if no specific country focus
    
    def _extract_keywords(self, title: str, content: str) -> List[str]:
        """Extract keywords from title and content"""
        text = f"{title} {content}".lower()
        
        # Simple keyword extraction based on our research focus
        keywords = []
        for keyword in self.keywords:
            if keyword.lower() in text:
                keywords.append(keyword)
        
        return keywords
    
    async def _process_and_normalize_content(self):
        """Process and normalize all collected content"""
        self.logger.info("Processing and normalizing collected content")
        
        processed_documents = []
        
        for doc in self.documents:
            try:
                # Clean and normalize content
                doc.content = self._clean_content(doc.content)
                doc.abstract = self._clean_content(doc.abstract)
                doc.title = self._clean_title(doc.title)
                
                # Remove duplicates based on title similarity
                if not self._is_duplicate(doc, processed_documents):
                    processed_documents.append(doc)
                    
            except Exception as e:
                self.logger.error(f"Error processing document {doc.title}: {e}")
                continue
        
        self.documents = processed_documents
        self.logger.info(f"Processed {len(self.documents)} unique documents")
    
    def _clean_content(self, content: str) -> str:
        """Clean and normalize content"""
        if not content:
            return ""
        
        # Remove extra whitespace
        content = re.sub(r'\s+', ' ', content)
        
        # Remove HTML tags
        content = re.sub(r'<[^>]+>', '', content)
        
        # Remove special characters but keep basic punctuation
        content = re.sub(r'[^\w\s\.\,\;\:\!\?\-\(\)]', '', content)
        
        return content.strip()
    
    def _clean_title(self, title: str) -> str:
        """Clean and normalize title"""
        if not title:
            return ""
        
        # Remove extra whitespace and normalize
        title = re.sub(r'\s+', ' ', title)
        return title.strip()
    
    def _is_duplicate(self, doc: ScrapedDocument, existing_docs: List[ScrapedDocument]) -> bool:
        """Check if document is a duplicate"""
        for existing_doc in existing_docs:
            # Check title similarity
            if self._calculate_similarity(doc.title, existing_doc.title) > 0.8:
                return True
            
            # Check DOI if available
            if doc.doi and existing_doc.doi and doc.doi == existing_doc.doi:
                return True
        
        return False
    
    def _calculate_similarity(self, text1: str, text2: str) -> float:
        """Calculate similarity between two texts"""
        # Simple Jaccard similarity
        words1 = set(text1.lower().split())
        words2 = set(text2.lower().split())
        
        intersection = len(words1.intersection(words2))
        union = len(words1.union(words2))
        
        return intersection / union if union > 0 else 0.0

# Example usage
async def main():
    """Example usage of the DataAcquisitionModule"""
    config = {
        'pubmed_api_key': '',  # Add your PubMed API key
        'ieee_api_key': '',    # Add your IEEE API key
    }
    
    async with DataAcquisitionModule(config) as scraper:
        documents = await scraper.collect_all_data()
        
        print(f"Collected {len(documents)} documents")
        for doc in documents[:5]:  # Show first 5 documents
            print(f"- {doc.title} ({doc.source}, {doc.country})")

if __name__ == "__main__":
    asyncio.run(main()) 