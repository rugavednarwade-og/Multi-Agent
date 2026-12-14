# 🔬 ResearchMind — Multi-Agent AI Research Pipeline

![Python](https://shields.io)
![LangChain](https://shields.io)
![Groq](https://shields.io)
![Tavily](https://shields.io)
![Streamlit](https://shields.io)

**ResearchMind** is an autonomous, four-stage multi-agent AI research assistant built with **LangChain**, **Groq**, **Tavily**, and **Streamlit**. Given any research topic, four specialized agents and LCEL chains collaborate sequentially—searching the live web, scraping full articles, drafting a structured report, and critically evaluating the final output with a score and actionable feedback.

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Key Features](#-key-features)
- [Pipeline Architecture](#-pipeline-architecture)
- [How It Works](#-how-it-works)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Installation & Setup](#-installation--setup)
- [Usage](#-usage)
- [Configuration Notes](#-configuration-notes)
- [Customization](#-customization)
- [Future Roadmap](#-future-roadmap)
- [Author](#-author)

---

## 🌟 Overview

Manual online research requires opening dozens of tabs, filtering out boilerplate HTML, synthesizing findings, and fact-checking structure. **ResearchMind** automates this entire workflow end-to-end:

1. **Search Agent:** Queries the live web via Tavily to gather recent titles, URLs, and snippets.
2. **Reader Agent:** Evaluates search results, selects the most relevant URL, and scrapes clean article text using BeautifulSoup.
3. **Writer Chain:** Synthesizes search snippets and scraped full-text content into a formal, structured research report.
4. **Critic Chain:** Acts as an independent reviewer—scoring the report out of 10 and highlighting strengths, weaknesses, and a one-line verdict.

---

## ✨ Key Features

- **🤖 4-Stage Autonomous Pipeline:** Combines tool-calling LangChain agents (`create_agent`) with deterministic LCEL prompt chains (`ChatPromptTemplate | llm | StrOutputParser`).
- **🌐 Real-Time Web Search & Deep Scraping:** Integrates **Tavily Search API** for fresh results and **BeautifulSoup4** (`lxml` / `html5lib`) to strip scripts, styles, navbars, and footers for clean text extraction.
- **⚡ High-Speed Groq Inference:** Powered by Groq (`openai/gpt-oss-20b` via `init_chat_model`) for rapid multi-step agent execution.
- **🎨 Custom Dark-Mode Streamlit UI:**
  - Live pipeline step tracker (`WAITING`, `● RUNNING`, `✓ DONE`) for all four stages.
  - Collapsible raw expanders to inspect intermediate Search Agent and Reader Agent outputs.
  - One-click **Download Report (`.md`)** button to export the generated Markdown report.
- **💻 Dual Execution Modes:** Run either the full interactive Streamlit web interface or the lightweight terminal CLI script.

---

## 🏗️ Pipeline Architecture

```text
┌──────────────────────┐
│    Research Topic    │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐     ┌──────────────────────┐
│   01. Search Agent   │────►│  Tavily Web Search   │ (Top 5 URLs & Snippets)
└──────────┬───────────┘     └──────────────────────┘
           │
           ▼
┌──────────────────────┐     ┌──────────────────────┐
│   02. Reader Agent   │────►│  BeautifulSoup4 URL  │ (Scrapes & Cleans HTML)
└──────────┬───────────┘     │       Scraper        │
           │                 └──────────────────────┘
           ▼
┌──────────────────────┐
│   03. Writer Chain   │  ◄── Synthesizes Search + Scraped Content into Report
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│   04. Critic Chain   │  ◄── Audits Report: Score (X/10), Strengths & Improvements
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│ Final Report (.md) & │
│   Critic Evaluation  │
└──────────────────────┘
```

---

## ⚙️ How It Works

| Stage | Component | Type | Responsibility |
| :--- | :--- | :--- | :--- |
| **Step 1** | `build_search_agent()` | Tool-Calling Agent | Invokes `web_search` (Tavily) to retrieve the top 5 web sources, titles, URLs, and snippets. |
| **Step 2** | `build_reader_agent()` | Tool-Calling Agent | Analyzes the top search results, picks the best URL, and runs `scrape_url` to extract up to 3,000 characters of clean text. |
| **Step 3** | `writer_chain` | LCEL Chain | Formats all gathered research into **Introduction**, **Key Findings**, **Conclusion**, and **Sources**. |
| **Step 4** | `critic_chain` | LCEL Chain | Evaluates the report strictly and outputs a `Score: X/10`, **Strengths**, **Areas to Improve**, and a **One-line verdict**. |

---

## 🛠️ Tech Stack

- **LLM & Agent Framework:** `langchain`, `langchain-core`, `langchain-community`, `langchain-groq`
- **Web Search Engine:** `tavily-python`
- **Web Scraping & Parsing:** `requests`, `beautifulsoup4`, `lxml`, `html5lib`
- **Frontend UI:** `streamlit` (with custom CSS styling & Google Fonts: *Syne*, *DM Mono*, *DM Sans*)
- **Utilities:** `python-dotenv`, `pydantic`, `aiohttp`, `tenacity`, `tiktoken`

---

## 📂 Project Structure

```text
Multi-Agent/
│
├── app.py                 # Streamlit web application & custom UI
├── main.py                # CLI version of the research pipeline
├── agents.py              # Search Agent, Reader Agent, Writer Chain, and Critic Chain
├── tools.py               # Custom @tool functions: web_search (Tavily) & scrape_url (BS4)
├── requirements.txt       # Python dependencies
├── .env                   # API keys (not committed to Git)
└── README.md              # Project documentation
```

---

## 🚀 Installation & Setup

### Prerequisites
- Python **3.10+**
- A **Groq API Key** — [Get one here](https://groq.com)
- A **Tavily API Key** — [Get one here](https://tavily.com)

### 1. Clone the Repository
```bash
git clone "https://github.com Agent.git"
cd "Multi Agent"
```

### 2. Create a Virtual Environment & Install Dependencies

Using **`uv`** (recommended):
```bash
uv venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

uv pip install -r requirements.txt
uv pip install langchain-groq streamlit
```

Or using standard **`pip`**:
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
pip install langchain-groq streamlit
```

### 3. Set Up Environment Variables
Create a `.env` file in the project root directory and add your API keys:

```env
GROQ_API_KEY=gsk_your_groq_api_key_here
TAVILY_API_KEY=tvly-your_tavily_api_key_here
```

---

## 💻 Usage

### Option 1: Run the Streamlit Web App (Recommended)
```bash
streamlit run app.py
```
1. Open the local URL in your browser (`http://localhost:8501`).
2. Enter any research topic (e.g., *"LLM agents 2025"*, *"CRISPR gene editing"*, *"Fusion energy progress"*).
3. Click **⚡ Run Research Pipeline** and monitor each agent in real time.
4. Expand the raw search/scraped panels to verify sources, review the Critic's score, and click **⬇ Download Report (.md)** to save your report.

### Option 2: Run via Command Line (CLI)
```bash
python main.py
```
Enter a research topic when prompted to print each agent's step-by-step output directly in your terminal.

---

## ⚠️ Configuration Notes

Before running, verify two small details in the codebase:
1. **API Key Variable in `agents.py`:** Ensure `api_key=groq_api_key` (without quotes) is passed into `init_chat_model(...)` rather than the string literal `"groq_api_key"`:
   ```python
   llm = init_chat_model(
       model_name="openai/gpt-oss-20b",
       model_provider="groq",
       api_key=groq_api_key
   )
   ```
2. **Tavily Parameter in `tools.py`:** Depending on your `tavily-python` version, `tavily_client.search(...)` expects `max_results=5` (instead of `num_results=5`) and returns `result["content"]` (instead of `result["snippet"]`).

---

## 🔧 Customization

- **Switch LLM Models:** Change `model_name` in `agents.py` (e.g., `llama-3.3-70b-versatile`, `openai/gpt-oss-20b`, or switch `model_provider` to `openai` or `google_genai`).
- **Adjust Scrape Length:** Increase or decrease the character slice `[:3000]` inside `scrape_url()` in `tools.py` depending on your model's context window.
- **Auto-Revision Loop:** Connect the `critic_chain` output back into a second pass of `writer_chain` so the report automatically revises itself based on the Critic's feedback.

---

## 🗺️ Future Roadmap

- [ ] **Iterative Self-Refinement:** Automatically trigger a rewrite loop if the Critic's score falls below `8/10`.
- [ ] **Multi-URL Deep Scraping:** Scrape and synthesize the top 3 search URLs in parallel rather than a single URL.
- [ ] **PDF & DOCX Export:** Add formatted PDF export alongside Markdown downloads.
- [ ] **Citation Verification:** Cross-check claims in the Writer's report against scraped source URLs.

---

## 👤 Author

**Rugaved Narwade**
- GitHub: [@rugavednarwade-og](https://github.com)
