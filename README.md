# AI Company Research Assistant

An AI-powered company research automation system that generates detailed company analysis reports by combining web crawling, LLM reasoning, competitor research, and automated PDF generation.

The system accepts a company name, automatically discovers the official website, crawls relevant pages, extracts business information, analyzes the company using Generative AI, identifies competitors, and generates a professional PDF research report.

---

# Features

## Automated Company Research

* Accepts company name as input
* Automatically finds official company website
* Crawls important company pages
* Extracts meaningful business information

## AI-Powered Analysis

Uses Large Language Models to generate:

* Company summary
* Products and services
* Business insights
* Potential pain points
* Market challenges

## Competitor Intelligence

Uses web search APIs to identify:

* Major competitors
* Competitor websites
* Industry alternatives

## Automated Report Generation

Generates:

* Structured company research report
* Professional PDF document
* Downloadable output

---

# System Architecture

```
                    User
                     |
                     |
              Streamlit UI
                     |
                     |
              FastAPI Backend
                     |
        -----------------------------
        |            |              |
        |            |              |
 Search Service  Crawler Service  AI Service
        |            |              |
     Serper     Crawl4AI       Gemini/OpenRouter
                     |
              Extractor Service
                     |
              Competitor Service
                     |
              Report Service
                     |
               PDF Generator
                     |
              Company Report PDF
```

---

# Tech Stack

## Backend

* Python
* FastAPI
* Uvicorn
* Pydantic

## Frontend

* Streamlit

## AI / LLM

* Google Gemini
* OpenRouter
* OpenAI compatible API

## Web Intelligence

* Crawl4AI
* BeautifulSoup
* Serper API

## Document Processing

* ReportLab
* Markdown processing

---

# Project Structure

```
company-research-assistant/

│
├── app/
│   │
│   ├── api/
│   │   └── routes.py
│   │
│   ├── models/
│   │   ├── request.py
│   │   └── response.py
│   │
│   ├── services/
│   │   ├── search_service.py
│   │   ├── crawler_service.py
│   │   ├── extractor_service.py
│   │   ├── ai_service.py
│   │   ├── competitor_service.py
│   │   ├── report_service.py
│   │   └── pdf_service.py
│   │
│   ├── prompts/
│   │   └── company_analysis.txt
│   │
│   ├── utils/
│   │   └── helpers.py
│   │
│   ├── config.py
│   └── main.py
│
├── frontend/
│   └── streamlit_app.py
│
├── output/
│   └── reports/
│
├── requirements.txt
├── .env
└── README.md
```

---

# Installation

## 1. Clone Repository

```bash
git clone <repository-url>

cd company-research-assistant
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate:

### Windows

```bash
venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Install Playwright Browser

Crawl4AI uses Playwright internally.

Run:

```bash
playwright install
```

---

# Environment Variables

Create `.env` file:

```env
GEMINI_API_KEY=your_gemini_key

OPENROUTER_API_KEY=your_openrouter_key

SERPER_API_KEY=your_serper_key
```

---

# Running Application

## Start FastAPI Backend

```bash
uvicorn app.main:app --reload
```

Backend runs:

```
http://127.0.0.1:8000
```

API Documentation:

```
http://127.0.0.1:8000/docs
```

---

## Start Streamlit Frontend

Open another terminal:

```bash
streamlit run frontend/streamlit_app.py
```

Frontend runs:

```
http://localhost:8501
```

---

# API Usage

## Endpoint

```
POST /research
```

## Request

```json
{
  "query": "Microsoft",
  "model": "google/gemini-2.5-flash"
}
```

## Response

```json
{
  "success": true,
  "message": "Research completed successfully.",
  "company_name": "Microsoft",
  "report": {
      "company_summary": "...",
      "products_services": [],
      "competitors": []
  }
}
```

---

# Workflow

Example:

Input:

```
Microsoft
```

System performs:

1. Find official website

```
https://www.microsoft.com
```

2. Crawl important pages

Examples:

* Homepage
* AI page
* Products
* Services
* Education pages

3. Extract content

4. Send information to LLM

5. Generate:

* Company overview
* Products
* Pain points

6. Search competitors

Example:

```
Amazon
Google
IBM
Oracle
Apple
```

7. Generate PDF report

Output:

```
output/reports/company_report.pdf
```

---

# Example Generated Report

The report contains:

## Company Summary

Overview of company business, products, and market position.

## Products & Services

AI-generated list of major offerings.

## Business Challenges

AI-generated pain points and market risks.

## Competitor Analysis

Competitor names with official websites.

---

# Future Improvements

* Discord bot integration
* Multi-company comparison
* Database storage
* Scheduled research jobs
* Advanced crawling strategies
* Vector database integration
* RAG-based historical company analysis

---

# Hackathon Notes

This project demonstrates an end-to-end AI automation pipeline combining:

* Web Intelligence
* Autonomous Data Collection
* LLM Reasoning
* Competitor Research
* Document Automation

The goal is to reduce manual company research effort through AI-powered automation.
