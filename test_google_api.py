#!/usr/bin/env python3
"""
Test script specifically for Google Custom Search API
"""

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
        return None
    
    return config

async def test_google_custom_search():
    """Test Google Custom Search API"""
    print("🔍 Testing Google Custom Search API")
    print("=" * 50)
    
    config = load_config()
    if not config:
        return
    
    api_key = config.get('GOOGLE_API_KEY', '')
    search_engine_id = config.get('GOOGLE_SEARCH_ENGINE_ID', '')
    
    print(f"API Key: {api_key[:10]}..." if api_key else "❌ Not configured")
    print(f"Search Engine ID: {search_engine_id[:20]}..." if search_engine_id else "❌ Not configured")
    print()
    
    if not api_key or api_key == "your_google_api_key_here":
        print("❌ Google API key not configured")
        print("\n💡 To get Google API key:")
        print("   1. Go to https://console.cloud.google.com/")
        print("   2. Create a new project")
        print("   3. Enable Custom Search API")
        print("   4. Create API Key in Credentials")
        return False
    
    if not search_engine_id or search_engine_id == "your_search_engine_id_here":
        print("❌ Google Search Engine ID not configured")
        print("\n💡 To get Search Engine ID:")
        print("   1. Go to https://cse.google.com/")
        print("   2. Create a new search engine")
        print("   3. Add sites: *.gov, *.gov.cn, *.gc.ca")
        print("   4. Copy the Search Engine ID")
        return False
    
    # Test the API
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
                    
                    print("✅ Google Custom Search API working!")
                    print(f"   Total results: {data.get('searchInformation', {}).get('totalResults', '0')}")
                    print(f"   Search time: {data.get('searchInformation', {}).get('searchTime', '0')} seconds")
                    
                    # Show sample results
                    items = data.get('items', [])
                    if items:
                        print(f"\n📄 Sample results:")
                        for i, item in enumerate(items[:3], 1):
                            title = item.get('title', 'No title')
                            url = item.get('link', 'No URL')
                            snippet = item.get('snippet', 'No snippet')
                            print(f"   {i}. {title}")
                            print(f"      URL: {url}")
                            print(f"      Snippet: {snippet[:100]}...")
                            print()
                    
                    return True
                else:
                    error_data = await response.text()
                    print(f"❌ Google API error: {response.status}")
                    print(f"   Error details: {error_data}")
                    return False
                    
    except Exception as e:
        print(f"❌ Google API test failed: {e}")
        return False

async def main():
    """Test Google Custom Search API"""
    success = await test_google_custom_search()
    
    if success:
        print("🎉 Google Custom Search API is working!")
        print("   You can now use it for enhanced web scraping.")
    else:
        print("\n💡 Troubleshooting:")
        print("   1. Make sure you enabled Custom Search API in Google Cloud Console")
        print("   2. Check that your API key is correct")
        print("   3. Verify your Search Engine ID is correct")
        print("   4. Ensure you have quota remaining (100 queries/day free)")

if __name__ == "__main__":
    asyncio.run(main()) 