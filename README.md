# AI Company Brochure Generator

## 1. Problem Statement
Creating a professional company brochure manually requires researching websites, identifying core products and services, writing structured descriptions, and formatting content. This application automates that workflow end-to-end using web scraping and Generative AI.

## 2. Project Objectives
- Build a modular Python application separating scraping, prompt design, LLM integration, and CLI orchestration.
- Safely extract and clean readable text from public company websites.
- Prevent LLM hallucinations and prompt injection using strict system constraints.
- Generate structured, downloadable company brochures.

## 3. Technologies Used
- **Python 3.14+** & **`uv`** (Dependency and environment management)
- **`requests`** (HTTP client for fetching public web pages)
- **`beautifulsoup4`** (HTML parsing and DOM cleanup)
- **`openai`** (Chat Completions API client connected to Gemini endpoints)
- **`python-dotenv`** (Secure environment variable loading)

## 4. Architecture Diagram
```text
USER ─► Enter Company URL ─► scraper.py (Validate & Scrape) ─► prompts.py (Build Prompt) ─► brochure.py (LLM API) ─► Formatted Brochure (.md)