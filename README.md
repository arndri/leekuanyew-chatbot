# What Would Lee Kuan Yew Do?

A production-quality Retrieval-Augmented Generation (RAG) chatbot that answers questions as if Lee Kuan Yew were responding, grounding every answer in publicly available sources.

## Architecture & Agent Workflow (LangGraph)

This project leverages LangGraph to orchestrate multiple AI agents in a structured pipeline:
1. **Intent Agent**: Analyzes the user's question, identifies the underlying intent, and generates an optimized search query.
2. **Search Agent**: Uses the Tavily API to search the web for relevant Lee Kuan Yew materials (speeches, interviews, books, etc.).
3. **Retrieve & Extract Agent**: Checks if the retrieved documents contain sufficient content. If not, it uses Tavily Extract API to pull full article content.
4. **Context Builder**: Merges the retrieved documents into a single context string to be injected into the LLM prompt.
5. **Answer Generator**: Uses an LLM (GPT-4o, simulating GPT-5 capabilities) constrained by a rigorous system prompt to generate an answer in the distinct persona of Lee Kuan Yew. It strictly avoids hallucination and explicitly states if sufficient evidence is lacking.
6. **Evaluator Agent**: Assesses the generated answer against the retrieved context to score for grounding, hallucination, style match, and overall quality.

## Why Tavily?

Tavily is chosen for its specialized capability to perform robust web searches and retrieve AI-ready context. It effectively bypasses many scraping issues and summarizes/extracts text efficiently, reducing the latency and complexity of traditional search + scrape pipelines.

## Prompt Engineering

The system heavily relies on structured, precise prompts:
- **Generation**: Constrained to answer *only* based on retrieved text, never hallucinating, maintaining a pragmatic and analytical tone, and never revealing its identity as an AI.
- **Evaluation**: A second LLM pass grades the answer objectively and provides structured JSON feedback based on grounding and style.

## Limitations
- Performance depends strictly on the quality and depth of the retrieved web documents.
- Context windows are limited, so large speeches must be truncated.
- The evaluation is done by an LLM, which is generally accurate but can still have minor blind spots.

## Future Improvements
- Implement a vector database to cache frequently retrieved speeches and documents.
- Add advanced chunking and semantic ranking before context building.
- Fine-tune a smaller, faster open-source LLM specifically on Lee Kuan Yew's communication style.

## Setup Instructions

1. **Install Dependencies**:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Or .\.venv\Scripts\Activate.ps1 on Windows
   pip install -r requirements.txt
   ```

2. **Environment Variables**:
   Copy `.env.example` to `.env` and fill in your keys:
   ```env
   OPENAI_API_KEY=your_key
   TAVILY_API_KEY=your_key
   ```

3. **Run the Server**:
   ```bash
   python main.py
   ```
   The application will be available at `http://localhost:8000`.
