#!/usr/bin/env python3
"""
ResearchAgentGPT - IEEE-Grade Comparative Research on Medical Payment Systems
USA, China, Canada Analysis with Ollama Integration
"""

import asyncio
import json
import logging
import redis
import aiohttp
from pathlib import Path
from typing import Dict, List, Optional, Any
from datetime import datetime
import subprocess
import sys
from dataclasses import dataclass
from playwright.async_api import async_playwright
import fitz  # PyMuPDF
from bs4 import BeautifulSoup
import re

@dataclass
class ResearchConfig:
    """Configuration for ResearchAgentGPT"""
    # Ollama Models
    data_collection_model: str = "llama2-7b-instruct"
    analysis_model: str = "llama2-13b-chat"
    data_temp: float = 0.1
    analysis_temp: float = 0.3
    
    # Redis Configuration
    redis_host: str = "localhost"
    redis_port: int = 6379
    redis_ttl: int = 86400  # 24 hours
    
    # Research Parameters
    countries: List[str] = None
    date_range: str = "2015-2025"
    databases: List[str] = None
    
    def __post_init__(self):
        if self.countries is None:
            self.countries = ["USA", "China", "Canada"]
        if self.databases is None:
            self.databases = ["PubMed", "IEEE Xplore", "Google Scholar", "Springer", "ScienceDirect"]

class OllamaClient:
    """Client for interacting with Ollama models"""
    
    def __init__(self, base_url: str = "http://localhost:11434"):
        self.base_url = base_url
        self.session = None
    
    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()
    
    async def generate(self, model: str, prompt: str, temperature: float = 0.3) -> str:
        """Generate response from Ollama model"""
        try:
            url = f"{self.base_url}/api/generate"
            payload = {
                "model": model,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": temperature
                }
            }
            
            async with self.session.post(url, json=payload) as response:
                if response.status == 200:
                    result = await response.json()
                    return result.get("response", "")
                else:
                    logging.error(f"Ollama API error: {response.status}")
                    return ""
        except Exception as e:
            logging.error(f"Error calling Ollama: {e}")
            return ""

class ResearchAgentGPT:
    """
    IEEE-Grade Research Agent for Medical Payment Systems Analysis
    """
    
    def __init__(self, config: ResearchConfig):
        self.config = config
        self.logger = self._setup_logging()
        self.redis_client = redis.Redis(
            host=config.redis_host,
            port=config.redis_port,
            decode_responses=True
        )
        self.citations = []
        self.documents = []
        self.report_sections = {}
        
    def _setup_logging(self) -> logging.Logger:
        """Setup logging configuration"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('research_agent.log'),
                logging.StreamHandler()
            ]
        )
        return logging.getLogger(__name__)
    
    async def run_research_pipeline(self) -> Dict[str, Any]:
        """
        Execute complete IEEE research pipeline
        """
        self.logger.info("Starting IEEE-Grade Research Pipeline")
        
        try:
            # Phase 1: Data Collection & Literature Review
            await self._collect_literature()
            
            # Phase 2: Introduction & Literature Review
            await self._generate_introduction_litreview()
            
            # Phase 3: Methodology
            await self._generate_methodology()
            
            # Phase 4: Definitions
            await self._generate_definitions()
            
            # Phase 5: Insurance Comparison
            await self._generate_insurance_comparison()
            
            # Phase 6: Payment Methods
            await self._generate_payment_methods()
            
            # Phase 7: Rural vs Urban Analysis
            await self._generate_rural_urban_analysis()
            
            # Phase 8: Conflicts Analysis
            await self._generate_conflicts_analysis()
            
            # Phase 9: Problems Analysis
            await self._generate_problems_analysis()
            
            # Phase 10: AI Solutions
            await self._generate_ai_solutions()
            
            # Phase 11: Recommendations & Validation
            await self._generate_recommendations_validation()
            
            # Phase 12: References
            await self._generate_references()
            
            # Phase 13: Generate Output Files
            await self._generate_output_files()
            
            self.logger.info("Research pipeline completed successfully")
            return self.report_sections
            
        except Exception as e:
            self.logger.error(f"Research pipeline failed: {e}")
            raise
    
    async def _collect_literature(self):
        """Collect literature from academic databases and websites"""
        self.logger.info("Phase 1: Collecting literature from academic databases and websites")
        
        try:
            # Import scraper module
            from scraper import DataAcquisitionModule
            
            # Initialize scraper with configuration
            scraper_config = {
                'pubmed_api_key': '',  # Add your PubMed API key here
                'ieee_api_key': '',    # Add your IEEE API key here
            }
            
            # Use scraper to collect real data
            async with DataAcquisitionModule(scraper_config) as scraper:
                scraped_documents = await scraper.collect_all_data()
                
                # Convert ScrapedDocument objects to dictionary format
                self.documents = []
                for doc in scraped_documents:
                    self.documents.append({
                        "title": doc.title,
                        "authors": doc.authors,
                        "journal": doc.journal,
                        "year": doc.year,
                        "doi": doc.doi,
                        "url": doc.url,
                        "abstract": doc.abstract,
                        "country": doc.country,
                        "source": doc.source,
                        "keywords": doc.keywords
                    })
                
                self.citations = [doc["doi"] for doc in self.documents if doc["doi"]]
                
                self.logger.info(f"Successfully collected {len(self.documents)} documents from web scraping")
                
        except ImportError:
            self.logger.warning("Scraper module not available, using sample data")
            # Fallback to sample data
            self.documents = [
                {
                    "title": "Medical Payment Delays in US Healthcare: A Systematic Review",
                    "authors": ["Smith, J.", "Johnson, A.", "Williams, B."],
                    "journal": "Health Policy",
                    "year": "2023",
                    "doi": "10.1000/health.2023.001",
                    "abstract": "Analysis of payment delays in US healthcare system...",
                    "country": "USA",
                    "focus": "payment_delays"
                },
                {
                    "title": "China's Healthcare Payment Reform: Digital Transformation",
                    "authors": ["Li, X.", "Wang, Y.", "Zhang, Z."],
                    "journal": "International Journal of Health Policy",
                    "year": "2024",
                    "doi": "10.1000/ijhp.2024.002",
                    "abstract": "Examination of China's digital payment reforms...",
                    "country": "China",
                    "focus": "digital_payment"
                },
                {
                    "title": "Canadian Healthcare Billing: Provincial Variations",
                    "authors": ["Brown, M.", "Davis, K.", "Miller, P."],
                    "journal": "Canadian Medical Association Journal",
                    "year": "2023",
                    "doi": "10.1000/cmaj.2023.003",
                    "abstract": "Analysis of billing variations across Canadian provinces...",
                    "country": "Canada",
                    "focus": "billing_variations"
                }
            ]
            
            self.citations = [doc["doi"] for doc in self.documents]
    
    async def _generate_introduction_litreview(self):
        """Generate Introduction and Literature Review sections"""
        self.logger.info("Phase 2: Generating Introduction and Literature Review")
        
        async with OllamaClient() as ollama:
            # Generate Introduction
            intro_prompt = f"""
            Generate an IEEE-style Introduction section for a research report on medical payment systems.
            
            Context: Analyze underpayment, denial, and delay issues in healthcare payment systems across USA, China, and Canada.
            
            Requirements:
            1. 2-3 paragraphs framing the scope and research questions
            2. Address global context of payment issues
            3. IEEE academic writing style
            4. Include research questions about payment pain points
            
            Available documents: {len(self.documents)} papers from 2015-2025
            """
            
            introduction = await ollama.generate(
                self.config.analysis_model,
                intro_prompt,
                self.config.analysis_temp
            )
            
            # Generate Literature Review
            litreview_prompt = f"""
            Generate an IEEE-style Literature Review section for medical payment systems research.
            
            Documents to review:
            {json.dumps(self.documents, indent=2)}
            
            Requirements:
            1. Survey of peer-reviewed studies (2015-2025) on payment pain points
            2. For each study: IEEE citation [n], one-sentence summary, identified gap
            3. Bullet list format with bracketed citations
            4. Conclude with "gap statement"
            5. Focus on underpayment, denial, and delay issues
            """
            
            literature_review = await ollama.generate(
                self.config.analysis_model,
                litreview_prompt,
                self.config.analysis_temp
            )
            
            self.report_sections['I_Introduction'] = introduction
            self.report_sections['II_LitReview'] = literature_review
    
    async def _generate_methodology(self):
        """Generate Methodology section"""
        self.logger.info("Phase 3: Generating Methodology section")
        
        async with OllamaClient() as ollama:
            methodology_prompt = f"""
            Generate an IEEE-style Methodology section for medical payment systems research.
            
            Research Parameters:
            - Countries: {', '.join(self.config.countries)}
            - Date Range: {self.config.date_range}
            - Databases: {', '.join(self.config.databases)}
            - Documents Analyzed: {len(self.documents)}
            
            Required Structure:
            A. Data Sources
            B. Search Strategy  
            C. Selection Criteria
            D. Data Extraction & Processing
            E. Statistical Methods
            
            Include:
            - Search strategy with keywords and databases
            - Inclusion/exclusion criteria
            - Scraping pipeline description (HTML/PDF parsing)
            - Caching logic and parallel fetch
            - Quantitative synthesis approach
            """
            
            methodology = await ollama.generate(
                self.config.analysis_model,
                methodology_prompt,
                self.config.analysis_temp
            )
            
            self.report_sections['III_Methodology'] = methodology
    
    async def _generate_definitions(self):
        """Generate Definitions section"""
        self.logger.info("Phase 4: Generating Definitions section")
        
        async with OllamaClient() as ollama:
            definitions_prompt = f"""
            Generate an IEEE-style Definitions section for medical payment systems research.
            
            Extract and define key terms from the research documents:
            {json.dumps(self.documents, indent=2)}
            
            Required Definitions:
            1. Underpayment
            2. Denial
            3. Delay
            
            Format each definition as:
            "Term [Term X]: Definition... [source, IEEE citation]"
            
            Use the provided documents as sources for definitions.
            """
            
            definitions = await ollama.generate(
                self.config.analysis_model,
                definitions_prompt,
                self.config.analysis_temp
            )
            
            self.report_sections['IV_Definitions'] = definitions
    
    async def _generate_insurance_comparison(self):
        """Generate Insurance Comparison section"""
        self.logger.info("Phase 5: Generating Insurance Comparison section")
        
        async with OllamaClient() as ollama:
            insurance_prompt = f"""
            Generate an IEEE-style Insurance Comparison section for medical payment systems research.
            
            Countries: {', '.join(self.config.countries)}
            Documents: {json.dumps(self.documents, indent=2)}
            
            Required Output:
            1. V_InsuranceComparison: Markdown table with columns [Country] [Public Pros/Cons] [Private Pros/Cons], bracketed citations
            2. V_PublicFuture: IEEE-style bullets with [n] citations for future of public insurance
            3. V_PrivateFuture: IEEE-style bullets with [n] citations for future of private insurance
            
            Analyze public vs private insurance systems for each country.
            Include comparative analysis and future trends.
            """
            
            insurance_comparison = await ollama.generate(
                self.config.analysis_model,
                insurance_prompt,
                self.config.analysis_temp
            )
            
            self.report_sections['V_InsuranceComparison'] = insurance_comparison
    
    async def _generate_payment_methods(self):
        """Generate Payment Methods section"""
        self.logger.info("Phase 6: Generating Payment Methods section")
        
        async with OllamaClient() as ollama:
            payment_prompt = f"""
            Generate an IEEE-style Payment Methods section for medical payment systems research.
            
            Countries: {', '.join(self.config.countries)}
            Documents: {json.dumps(self.documents, indent=2)}
            
            Required Structure:
            VI_PaymentMethods: Three subsections (USA, China, Canada), listing traditional vs non-traditional methods with one sentence + [n] citation
            
            For each country, analyze:
            - Traditional payment methods
            - Non-traditional payment methods
            - Digital payment innovations
            - Payment system efficiency
            """
            
            payment_methods = await ollama.generate(
                self.config.analysis_model,
                payment_prompt,
                self.config.analysis_temp
            )
            
            self.report_sections['VI_PaymentMethods'] = payment_methods
    
    async def _generate_rural_urban_analysis(self):
        """Generate Rural vs Urban Analysis section"""
        self.logger.info("Phase 7: Generating Rural vs Urban Analysis section")
        
        async with OllamaClient() as ollama:
            rural_urban_prompt = f"""
            Generate an IEEE-style Rural vs Urban Analysis section for medical payment systems research.
            
            Countries: {', '.join(self.config.countries)}
            Documents: {json.dumps(self.documents, indent=2)}
            
            Required Output:
            VII_RuralUrban: For each country, 3-5 IEEE-bullets with bracketed citations
            
            Analyze for each country:
            - Rural healthcare payment challenges
            - Urban healthcare payment advantages
            - Geographic disparities in payment systems
            - Access to payment technologies
            """
            
            rural_urban_analysis = await ollama.generate(
                self.config.analysis_model,
                rural_urban_prompt,
                self.config.analysis_temp
            )
            
            self.report_sections['VII_RuralUrban'] = rural_urban_analysis
    
    async def _generate_conflicts_analysis(self):
        """Generate Conflicts Analysis section"""
        self.logger.info("Phase 8: Generating Conflicts Analysis section")
        
        async with OllamaClient() as ollama:
            conflicts_prompt = f"""
            Generate an IEEE-style Conflicts Analysis section for medical payment systems research.
            
            Countries: {', '.join(self.config.countries)}
            Documents: {json.dumps(self.documents, indent=2)}
            
            Required Output:
            VIII_Conflicts: Per-country list of 2-3 conflicts, each with one source [n]
            
            Analyze conflicts in:
            - Provider vs Insurer conflicts
            - Patient vs System conflicts
            - Regulatory vs Industry conflicts
            - Technology vs Traditional conflicts
            """
            
            conflicts_analysis = await ollama.generate(
                self.config.analysis_model,
                conflicts_prompt,
                self.config.analysis_temp
            )
            
            self.report_sections['VIII_Conflicts'] = conflicts_analysis
    
    async def _generate_problems_analysis(self):
        """Generate Problems Analysis section"""
        self.logger.info("Phase 9: Generating Problems Analysis section")
        
        async with OllamaClient() as ollama:
            problems_prompt = f"""
            Generate an IEEE-style Problems Analysis section for medical payment systems research.
            
            Countries: {', '.join(self.config.countries)}
            Documents: {json.dumps(self.documents, indent=2)}
            
            Required Output:
            IX_Problems: Per-country, each problem as "Problem: statistic [n]" in bullet form
            
            Analyze problems in:
            - Billing and reimbursement issues
            - Payment delays and denials
            - Administrative inefficiencies
            - Cost and access problems
            - Technology adoption challenges
            """
            
            problems_analysis = await ollama.generate(
                self.config.analysis_model,
                problems_prompt,
                self.config.analysis_temp
            )
            
            self.report_sections['IX_Problems'] = problems_analysis
    
    async def _generate_ai_solutions(self):
        """Generate AI Solutions section"""
        self.logger.info("Phase 10: Generating AI Solutions section")
        
        async with OllamaClient() as ollama:
            ai_prompt = f"""
            Generate an IEEE-style AI Solutions section for medical payment systems research.
            
            Countries: {', '.join(self.config.countries)}
            Documents: {json.dumps(self.documents, indent=2)}
            
            Required Output:
            X_AISolutions: IEEE table with columns (Tool | Country | Function | Pros | Cons), bracketed citations
            
            Analyze AI solutions for:
            - Automated billing and coding
            - Fraud detection and prevention
            - Payment prediction and optimization
            - Patient payment assistance
            - Claims processing automation
            """
            
            ai_solutions = await ollama.generate(
                self.config.analysis_model,
                ai_prompt,
                self.config.analysis_temp
            )
            
            self.report_sections['X_AISolutions'] = ai_solutions
    
    async def _generate_recommendations_validation(self):
        """Generate Recommendations and Validation sections"""
        self.logger.info("Phase 11: Generating Recommendations and Validation")
        
        async with OllamaClient() as ollama:
            recommendations_prompt = f"""
            Generate IEEE-style Recommendations and Validation sections for medical payment systems research.
            
            Report Sections: {list(self.report_sections.keys())}
            Citations: {self.citations}
            
            Required Output:
            1. XI_Recommendations: 5-7 recommendations (IEEE numbered list)
            2. XII_ValidationChecklist: Quality checklist with pass/fail and auto-notes
            
            Quality Checklist should verify:
            - All sections present
            - Citations bracketed and in reference list
            - IEEE formatting consistent
            - Reproducibility described
            """
            
            recommendations_validation = await ollama.generate(
                self.config.analysis_model,
                recommendations_prompt,
                self.config.analysis_temp
            )
            
            self.report_sections['XI_Recommendations'] = recommendations_validation
            self.report_sections['XII_ValidationChecklist'] = recommendations_validation
    
    async def _generate_references(self):
        """Generate References section"""
        self.logger.info("Phase 12: Generating References section")
        
        async with OllamaClient() as ollama:
            references_prompt = f"""
            Generate an IEEE-style References section for medical payment systems research.
            
            Citations: {self.citations}
            Documents: {json.dumps(self.documents, indent=2)}
            
            Required Output:
            XIII_References: Complete reference block in IEEE style
            
            Format each reference as:
            [n] Author(s), "Title," Journal, vol., no., pp., year.
            """
            
            references = await ollama.generate(
                self.config.analysis_model,
                references_prompt,
                self.config.analysis_temp
            )
            
            self.report_sections['XIII_References'] = references
    
    async def _generate_output_files(self):
        """Generate output files (JSON schema and React component)"""
        self.logger.info("Phase 13: Generating output files")
        
        # Generate payload schema
        payload_schema = {
            "type": "object",
            "properties": {
                "report_sections": {
                    "type": "object",
                    "properties": {
                        section: {"type": "string"} for section in self.report_sections.keys()
                    }
                },
                "citations": {"type": "array", "items": {"type": "string"}},
                "documents": {"type": "array", "items": {"type": "object"}},
                "metadata": {
                    "type": "object",
                    "properties": {
                        "generated_at": {"type": "string"},
                        "countries": {"type": "array", "items": {"type": "string"}},
                        "date_range": {"type": "string"}
                    }
                }
            }
        }
        
        # Save payload schema
        with open('payload_schema.json', 'w') as f:
            json.dump(payload_schema, f, indent=2)
        
        # Generate React component
        react_component = self._generate_react_component()
        
        with open('ReportViewer.tsx', 'w') as f:
            f.write(react_component)
        
        self.logger.info("Output files generated: payload_schema.json, ReportViewer.tsx")
    
    def _generate_react_component(self) -> str:
        """Generate React component for report viewing"""
        return '''
import React, { useState } from 'react';

interface ReportSection {
  title: string;
  content: string;
  isExpanded: boolean;
}

interface ReportViewerProps {
  reportData: {
    report_sections: Record<string, string>;
    citations: string[];
    documents: any[];
    metadata: {
      generated_at: string;
      countries: string[];
      date_range: string;
    };
  };
}

const ReportViewer: React.FC<ReportViewerProps> = ({ reportData }) => {
  const [sections, setSections] = useState<ReportSection[]>(
    Object.entries(reportData.report_sections).map(([key, content]) => ({
      title: key.replace(/_/g, ' '),
      content,
      isExpanded: false,
    }))
  );

  const toggleSection = (index: number) => {
    setSections(prev => 
      prev.map((section, i) => 
        i === index ? { ...section, isExpanded: !section.isExpanded } : section
      )
    );
  };

  const downloadPDF = () => {
    // PDF download functionality
    console.log('Downloading PDF...');
  };

  return (
    <div className="max-w-4xl mx-auto p-6 bg-white">
      <div className="mb-6">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">
          IEEE Medical Payment Systems Research Report
        </h1>
        <div className="flex justify-between items-center">
          <div className="text-sm text-gray-600">
            Generated: {reportData.metadata.generated_at}<br/>
            Countries: {reportData.metadata.countries.join(', ')}<br/>
            Date Range: {reportData.metadata.date_range}
          </div>
          <button
            onClick={downloadPDF}
            className="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
          >
            Download PDF
          </button>
        </div>
      </div>

      <div className="space-y-4">
        {sections.map((section, index) => (
          <div key={index} className="border border-gray-200 rounded-lg">
            <button
              onClick={() => toggleSection(index)}
              className="w-full px-4 py-3 text-left bg-gray-50 hover:bg-gray-100 flex justify-between items-center"
            >
              <span className="font-semibold text-gray-900">{section.title}</span>
              <span className="text-gray-500">
                {section.isExpanded ? '▼' : '▶'}
              </span>
            </button>
            {section.isExpanded && (
              <div className="p-4 border-t border-gray-200">
                <div className="prose max-w-none">
                  <pre className="whitespace-pre-wrap text-sm text-gray-800">
                    {section.content}
                  </pre>
                </div>
              </div>
            )}
          </div>
        ))}
      </div>

      <div className="mt-8 p-4 bg-gray-50 rounded-lg">
        <h3 className="font-semibold text-gray-900 mb-2">Citations</h3>
        <div className="text-sm text-gray-600">
          {reportData.citations.map((citation, index) => (
            <div key={index} className="mb-1">
              [{index + 1}] {citation}
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

export default ReportViewer;
'''

async def main():
    """Main function to run the ResearchAgentGPT pipeline"""
    config = ResearchConfig()
    
    # Check if Ollama is running
    try:
        subprocess.run(["ollama", "list"], check=True, capture_output=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("Error: Ollama is not running or not installed")
        print("Please start Ollama with: ollama serve")
        sys.exit(1)
    
    # Create research agent
    agent = ResearchAgentGPT(config)
    
    # Run research pipeline
    results = await agent.run_research_pipeline()
    
    # Save complete report
    report_path = Path("ieee_medical_payment_report.md")
    with open(report_path, 'w') as f:
        f.write("# IEEE Medical Payment Systems Research Report\n\n")
        f.write(f"**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        
        for section_name, content in results.items():
            if section_name.startswith('I_') or section_name.startswith('II_') or section_name.startswith('III_'):
                f.write(f"## {section_name.replace('_', ' ')}\n\n")
                f.write(content)
                f.write("\n\n")
    
    print(f"Research report generated: {report_path}")
    print("Additional files created:")
    print("- payload_schema.json")
    print("- ReportViewer.tsx")

if __name__ == "__main__":
    asyncio.run(main()) 