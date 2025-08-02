#!/usr/bin/env python3
"""
Test script for API keys
Helps verify that your API keys are working correctly
"""

import os
import asyncio
import aiohttp
import json
from pathlib import Path

def load_config():
    """Load configuration from config.env file"""
    config = {}
    config_file = Path("config.env")
    
    if config_file.exists():
        with open(config_file, 'r') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, value = line.split('=', 1)
                    config[key] = value
    else:
        print("❌ config.env file not found!")
        print("💡 Create config.env file with your API keys")
        return None
    
    return config

async def test_pubmed_api(api_key: str):
    """Test PubMed API key"""
    print("🔍 Testing PubMed API...")
    
    if not api_key or api_key == "your_pubmed_api_key_here":
        print("❌ PubMed API key not configured")
        return False
    
    url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
    params = {
        'db': 'pubmed',
        'term': 'healthcare payment',
        'retmax': 5,
        'retmode': 'json',
        'api_key': api_key
    }
    
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url, params=params) as response:
                if response.status == 200:
                    data = await response.json()
                    count = data.get('esearchresult', {}).get('count', '0')
                    print(f"✅ PubMed API working! Found {count} articles")
                    return True
                else:
                    print(f"❌ PubMed API error: {response.status}")
                    return False
    except Exception as e:
        print(f"❌ PubMed API test failed: {e}")
        return False

async def test_ieee_api(api_key: str):
    """Test IEEE Xplore API key"""
    print("🔍 Testing IEEE Xplore API...")
    
    if not api_key or api_key == "your_ieee_api_key_here":
        print("❌ IEEE API key not configured")
        return False
    
    url = "http://ieeexplore.ieee.org/rest/search"
    params = {
        'querytext': 'healthcare payment',
        'rowsPerPage': 5,
        'returnType': 'SEARCH'
    }
    headers = {
        'X-API-Key': api_key
    }
    
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url, params=params, headers=headers) as response:
                if response.status == 200:
                    data = await response.json()
                    total_records = data.get('totalRecords', '0')
                    print(f"✅ IEEE API working! Found {total_records} articles")
                    return True
                else:
                    print(f"❌ IEEE API error: {response.status}")
                    return False
    except Exception as e:
        print(f"❌ IEEE API test failed: {e}")
        return False

async def test_google_api(api_key: str, search_engine_id: str):
    """Test Google Custom Search API key"""
    print("🔍 Testing Google Custom Search API...")
    
    if not api_key or api_key == "your_google_api_key_here":
        print("❌ Google API key not configured")
        return False
    
    if not search_engine_id or search_engine_id == "your_search_engine_id_here":
        print("❌ Google Search Engine ID not configured")
        return False
    
    url = "https://www.googleapis.com/customsearch/v1"
    params = {
        'key': api_key,
        'cx': search_engine_id,
        'q': 'healthcare payment policy',
        'num': 5
    }
    
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url, params=params) as response:
                if response.status == 200:
                    data = await response.json()
                    total_results = data.get('searchInformation', {}).get('totalResults', '0')
                    print(f"✅ Google API working! Found {total_results} results")
                    return True
                else:
                    print(f"❌ Google API error: {response.status}")
                    return False
    except Exception as e:
        print(f"❌ Google API test failed: {e}")
        return False

async def main():
    """Test all API keys"""
    print("🔑 API Key Testing Tool")
    print("=" * 40)
    
    # Load configuration
    config = load_config()
    if not config:
        return
    
    print("📋 Configuration loaded from config.env")
    print()
    
    # Test each API
    results = {}
    
    # Test PubMed
    pubmed_key = config.get('PUBMED_API_KEY', '')
    results['pubmed'] = await test_pubmed_api(pubmed_key)
    
    # Test IEEE
    ieee_key = config.get('IEEE_API_KEY', '')
    results['ieee'] = await test_ieee_api(ieee_key)
    
    # Test Google
    google_key = config.get('GOOGLE_API_KEY', '')
    google_se_id = config.get('GOOGLE_SEARCH_ENGINE_ID', '')
    results['google'] = await test_google_api(google_key, google_se_id)
    
    # Summary
    print("\n📊 Test Results Summary:")
    print("=" * 40)
    
    working_apis = sum(results.values())
    total_apis = len(results)
    
    for api, working in results.items():
        status = "✅ Working" if working else "❌ Not Working"
        print(f"  {api.upper()}: {status}")
    
    print(f"\n🎯 {working_apis}/{total_apis} APIs are working")
    
    if working_apis == 0:
        print("\n💡 To get API keys:")
        print("  1. PubMed: https://ncbiinsights.ncbi.nlm.nih.gov/2017/11/02/new-api-keys-for-the-e-utilities/")
        print("  2. IEEE: https://developer.ieee.org/")
        print("  3. Google: https://console.cloud.google.com/")
    elif working_apis < total_apis:
        print("\n⚠️  Some APIs are not working. Check your config.env file.")
    else:
        print("\n🎉 All APIs are working! You can now run full scraping.")

if __name__ == "__main__":
    asyncio.run(main()) 