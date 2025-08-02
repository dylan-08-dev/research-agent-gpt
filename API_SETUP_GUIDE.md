# 🔑 API Key Setup Guide

This guide will help you get the API keys needed for full web scraping functionality.

## 📋 Required API Keys

### 1. PubMed API Key (Required for Academic Papers)

#### **Step 1: Create NCBI Account**
1. Go to [NCBI Account Registration](https://www.ncbi.nlm.nih.gov/account/register/)
2. Fill out the registration form with your email and password
3. Verify your email address by clicking the link sent to your email

#### **Step 2: Generate API Key**
1. Log in to your NCBI account at [NCBI Account Settings](https://www.ncbi.nlm.nih.gov/account/settings/)
2. Scroll down to the "API Keys" section
3. Click "Generate API Key"
4. Copy your API key (it will look like: `1234567890abcdef1234567890abcdef12345678`)

#### **Step 3: Test Your PubMed Key**
```bash
# Test your PubMed API key
python3 test_api_keys.py
```

### 2. IEEE Xplore API Key (Required for Academic Papers)

#### **Step 1: Register for IEEE Developer Account**
1. Go to [IEEE Developer Portal](https://developer.ieee.org/)
2. Click "Sign Up" or "Register"
3. Complete the registration process with your email and password

#### **Step 2: Create Application**
1. Log in to IEEE Developer Portal
2. Go to "My Applications" in the top menu
3. Click "Create New Application"
4. Fill out the application form:
   - **Application Name**: `ResearchAgentGPT`
   - **Description**: `Academic research on medical payment systems`
   - **Website**: Your website or GitHub repository URL
   - **Use Case**: `Academic research and data collection`
5. Submit the application

#### **Step 3: Get API Key**
1. After approval (usually 1-2 business days), go to "My Applications"
2. Find your `ResearchAgentGPT` application
3. Copy the API key from the application details

#### **Step 4: Test Your IEEE Key**
```bash
# Test your IEEE API key
python3 test_api_keys.py
```

### 3. Google Custom Search API Key (Optional, for Enhanced Search)

#### **Step 1: Create Google Cloud Project**
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Click "Select a project" > "New Project"
3. Name your project (e.g., "ResearchAgentGPT")
4. Click "Create"

#### **Step 2: Enable Custom Search API**
1. In your project, go to "APIs & Services" > "Library"
2. Search for "Custom Search API"
3. Click on it and click "Enable"

#### **Step 3: Create API Key**
1. Go to "APIs & Services" > "Credentials"
2. Click "Create Credentials" > "API Key"
3. Copy your API key
4. (Optional) Click "Restrict Key" and add restrictions for security

#### **Step 4: Create Custom Search Engine**
1. Go to [Google Custom Search](https://cse.google.com/)
2. Click "Add" to create a new search engine
3. Fill out the form:
   - **Sites to search**: Add these sites:
     - `*.gov` (US government sites)
     - `*.gov.cn` (Chinese government sites)
     - `*.gc.ca` (Canadian government sites)
   - **Name**: `ResearchAgentGPT Search`
4. Click "Create"
5. Copy your Search Engine ID (looks like: `123456789012345678901:abcdefghijk`)

#### **Step 5: Test Your Google Key**
```bash
# Test your Google API key
python3 test_api_keys.py
```

## 🔧 Configuration Setup

### **Step 1: Edit config.env File**
Open `config.env` in the research_agent_system directory and replace the placeholder values:

```bash
# Edit the config file
nano config.env
```

### **Step 2: Add Your API Keys**
Replace the placeholder values with your actual API keys:

```env
# PubMed API Key
PUBMED_API_KEY=your_actual_pubmed_api_key_here

# IEEE Xplore API Key  
IEEE_API_KEY=your_actual_ieee_api_key_here

# Google Custom Search API Key (Optional)
GOOGLE_API_KEY=your_actual_google_api_key_here
GOOGLE_SEARCH_ENGINE_ID=your_actual_search_engine_id_here
```

### **Step 3: Test Your Configuration**
```bash
# Test all your API keys
python3 test_api_keys.py
```

You should see output like:
```
🔑 API Key Testing Tool
========================================
📋 Configuration loaded from config.env

🔍 Testing PubMed API...
✅ PubMed API working! Found 1234 articles

🔍 Testing IEEE Xplore API...
✅ IEEE API working! Found 567 articles

🔍 Testing Google Custom Search API...
✅ Google API working! Found 89 results

📊 Test Results Summary:
========================================
  PUBMED: ✅ Working
  IEEE: ✅ Working
  GOOGLE: ✅ Working

🎯 3/3 APIs are working

🎉 All APIs are working! You can now run full scraping.
```

## 🚀 Using the APIs

### **Option 1: Full Scraping (with API keys)**
```bash
# Run the full research pipeline with real data
python3 main.py
```

### **Option 2: Test Scraper Only**
```bash
# Test the scraper functionality
python3 test_scraper.py
# Choose option 1 for full scraping
```

### **Option 3: Government Websites Only (no API keys needed)**
```bash
# Test government website scraping (no API keys required)
python3 test_scraper.py
# Choose option 2
```

## 🔍 What Each API Does

### **PubMed API**
- Searches for peer-reviewed medical articles
- Keywords: "underpayment", "claim denial", "payment delay"
- Date range: 2015-2025
- Returns: Article titles, abstracts, authors, DOIs

### **IEEE Xplore API**
- Searches for technical papers and conference proceedings
- Keywords: "healthcare payment", "medical billing", "insurance systems"
- Date range: 2015-2025
- Returns: Technical papers, research reports, conference proceedings

### **Google Custom Search API**
- Searches government websites for policy documents
- Sites: .gov, .gov.cn, .gc.ca domains
- Keywords: "payment policy", "billing regulations", "healthcare policy"
- Returns: Government reports, policy documents, regulations

## ⚠️ Important Notes

### **Rate Limits**
- **PubMed**: 10 requests per second with API key
- **IEEE**: Varies by subscription level
- **Google**: 100 queries per day (free tier)

### **Costs**
- **PubMed**: Free
- **IEEE**: Free for basic access, paid for premium
- **Google**: Free tier available, paid for higher usage

### **Security**
- Keep your API keys secure
- Don't commit them to public repositories
- Use environment variables in production

## 🆘 Troubleshooting

### **PubMed API Issues**
- **Error**: "API key not found"
  - Solution: Make sure you've generated an API key in your NCBI account
- **Error**: "Rate limit exceeded"
  - Solution: Wait a few seconds between requests

### **IEEE API Issues**
- **Error**: "Application not approved"
  - Solution: Wait 1-2 business days for approval
- **Error**: "Invalid API key"
  - Solution: Check that you copied the key correctly

### **Google API Issues**
- **Error**: "API not enabled"
  - Solution: Enable Custom Search API in Google Cloud Console
- **Error**: "Quota exceeded"
  - Solution: Upgrade to paid tier or wait for daily reset

## 📞 Support

If you have issues getting API keys:

1. **PubMed**: Contact NCBI support at [help@ncbi.nlm.nih.gov](mailto:help@ncbi.nlm.nih.gov)
2. **IEEE**: Contact IEEE Developer Support at [developer-support@ieee.org](mailto:developer-support@ieee.org)
3. **Google**: Check [Google Cloud Documentation](https://cloud.google.com/docs)

## 🎯 Next Steps

Once you have your API keys working:

1. **Test the scraper**: `python3 test_scraper.py`
2. **Run full research**: `python3 main.py`
3. **Generate reports**: Check the generated `ieee_medical_payment_report.md`
4. **Customize research**: Edit the keywords and parameters in `config.env` 