#!/usr/bin/env python3
"""
Test script for DataAcquisitionModule
Demonstrates web scraping capabilities
"""

import asyncio
import json
from pathlib import Path
from scraper import DataAcquisitionModule

async def test_scraper():
    """Test the scraper functionality"""
    
    print("🔍 Testing DataAcquisitionModule")
    print("=" * 50)
    
    # Configuration (without API keys for demo)
    config = {
        'pubmed_api_key': '',  # Would need real API key for PubMed
        'ieee_api_key': '',    # Would need real API key for IEEE
    }
    
    try:
        async with DataAcquisitionModule(config) as scraper:
            print("📡 Starting data collection...")
            
            # Test government website scraping
            print("\n🌐 Testing government website scraping...")
            
            # Test with a few specific URLs
            test_urls = {
                "USA": ["https://www.cms.gov/"],
                "China": ["http://www.nhc.gov.cn/"],
                "Canada": ["https://www.canada.ca/en/health-canada.html"]
            }
            
            for country, urls in test_urls.items():
                print(f"\n📋 Testing {country} government sites...")
                for url in urls:
                    try:
                        await scraper._scrape_single_site(url, country, 'government')
                        print(f"  ✅ Successfully scraped: {url}")
                    except Exception as e:
                        print(f"  ❌ Failed to scrape {url}: {e}")
            
            # Test content processing
            print("\n🔧 Testing content processing...")
            await scraper._process_and_normalize_content()
            
            print(f"\n📊 Results:")
            print(f"  - Total documents collected: {len(scraper.documents)}")
            
            # Show sample documents
            print(f"\n📄 Sample documents:")
            for i, doc in enumerate(scraper.documents[:3]):
                print(f"  {i+1}. {doc.title}")
                print(f"     Source: {doc.source}, Country: {doc.country}")
                print(f"     URL: {doc.url}")
                print()
            
            # Save results
            results_file = Path("scraping_results.json")
            with open(results_file, 'w') as f:
                json.dump([{
                    'title': doc.title,
                    'authors': doc.authors,
                    'journal': doc.journal,
                    'year': doc.year,
                    'doi': doc.doi,
                    'url': doc.url,
                    'abstract': doc.abstract[:200] + "..." if len(doc.abstract) > 200 else doc.abstract,
                    'source': doc.source,
                    'country': doc.country,
                    'keywords': doc.keywords
                } for doc in scraper.documents], f, indent=2)
            
            print(f"💾 Results saved to: {results_file}")
            
    except Exception as e:
        print(f"❌ Scraper test failed: {e}")
        print("\n💡 Note: This is a demo. For full functionality:")
        print("   1. Add API keys to config.env")
        print("   2. Install required dependencies")
        print("   3. Ensure internet connection")

async def test_without_api_keys():
    """Test scraper without API keys (government websites only)"""
    
    print("🔍 Testing DataAcquisitionModule (Government Websites Only)")
    print("=" * 60)
    
    config = {
        'pubmed_api_key': '',
        'ieee_api_key': '',
    }
    
    try:
        async with DataAcquisitionModule(config) as scraper:
            print("🌐 Testing government website scraping...")
            
            # Focus on government websites (no API keys needed)
            test_urls = {
                "USA": [
                    "https://www.cms.gov/",
                    "https://www.hhs.gov/"
                ],
                "Canada": [
                    "https://www.canada.ca/en/health-canada.html"
                ]
            }
            
            for country, urls in test_urls.items():
                print(f"\n📋 Testing {country} government sites...")
                for url in urls:
                    try:
                        await scraper._scrape_single_site(url, country, 'government')
                        print(f"  ✅ Successfully scraped: {url}")
                    except Exception as e:
                        print(f"  ❌ Failed to scrape {url}: {e}")
            
            # Process results
            await scraper._process_and_normalize_content()
            
            print(f"\n📊 Results:")
            print(f"  - Documents collected: {len(scraper.documents)}")
            
            if scraper.documents:
                print(f"\n📄 Sample document:")
                doc = scraper.documents[0]
                print(f"  Title: {doc.title}")
                print(f"  Source: {doc.source}")
                print(f"  Country: {doc.country}")
                print(f"  URL: {doc.url}")
                print(f"  Content length: {len(doc.content)} characters")
            
    except Exception as e:
        print(f"❌ Test failed: {e}")

if __name__ == "__main__":
    print("Choose test mode:")
    print("1. Full test (requires API keys)")
    print("2. Government websites only (no API keys needed)")
    
    choice = input("Enter choice (1 or 2): ").strip()
    
    if choice == "1":
        asyncio.run(test_scraper())
    elif choice == "2":
        asyncio.run(test_without_api_keys())
    else:
        print("Invalid choice. Running government websites test...")
        asyncio.run(test_without_api_keys()) 