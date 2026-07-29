# What Would Lee Kuan Yew Do?

A production-quality Retrieval-Augmented Generation (RAG) chatbot that answers questions as if Lee Kuan Yew were responding, grounding every answer in publicly available sources.

## Lee Kuan Yew Chatbot Implementation

This chatbot is designed to deeply emulate the late Minister Mentor Lee Kuan Yew's authoritative, pragmatic, and analytical communication style.

### Chat Example
**User:** *"What is more important for a developing nation: democracy or discipline?"*

**LKY Bot:** *"I have always maintained that the ultimate test of any political system is whether it improves the standard of living for the majority of its people. For a developing nation, discipline is more important than democracy. In the early stages of a nation's development, social stability and a strong, effective government are the foundations of economic progress. You cannot simply graft a democratic system onto a society that lacks the cultural habits and institutions to sustain it. Democracy must evolve naturally alongside economic development, not be imposed at the expense of order and progress."*

*(A side panel in the UI also displays a generated evaluation score on how well this matches his style, confirms 0 hallucinations, and lists the exact URLs of the retrieved speeches used to generate the answer).*

## Technical Approach & Implementation Notes

### Technical Architecture
The project leverages **LangGraph** to orchestrate multiple AI agents in a structured, sequential pipeline. This ensures that the context retrieval, answer generation, and evaluation are tightly controlled rather than relying on a single, monolithic LLM prompt.

1. **Intent Agent**: Analyzes the user's question, identifies the underlying intent, and generates an optimized search query specifically targeting Lee Kuan Yew's speeches, interviews, and memoirs.
2. **Search Agent**: Uses the Tavily API to scour the web for relevant materials.
3. **Retrieve & Extract Agent**: Checks if the retrieved documents contain sufficient content. If Tavily only returned a summary, it uses the Tavily Extract API to pull the full article text. To prevent token limits, text is truncated at 5,000 characters per document.
4. **Context Builder**: Merges the retrieved documents into a single context string to be injected into the LLM prompt.
5. **Answer Generator**: Uses the LLM constrained by a rigorous, first-person persona system prompt to generate the answer. It strictly avoids hallucination and explicitly states if sufficient evidence is lacking.
6. **Evaluator Agent**: Assesses the generated answer against the retrieved context to score for grounding, hallucination, style match, and overall quality using structured JSON output.

### Model Choices
- **Generation & Evaluation**: `gpt-4o-mini`. Initially scoped for a heavier model (GPT-4o), we shifted to `gpt-4o-mini` to drastically reduce token costs and eliminate strict API rate limits while maintaining high reasoning capabilities.

### Data Sources & Retrieval
Due to time constraints, compiling a comprehensive, static dataset of all Lee Kuan Yew's speeches, books, and interviews was not feasible. Therefore, this project takes a dynamic, web-based RAG approach. 

We use the **Tavily Search API** specifically because it is optimized for LLM pipelines. Instead of returning raw HTML that needs complex scraping and cleaning, Tavily searches the live web for LKY's materials and returns AI-ready context. This bypasses the latency and complexity of traditional search + scrape pipelines, guaranteeing high-quality textual data without needing a pre-compiled vector database.

### Evaluation Methods
Evaluation is automated in a dedicated LangGraph node. After the answer is generated, the prompt, the context, and the answer are passed to an Evaluator Agent. This agent is prompted to evaluate the answer strictly out of 10 for style match, and returns booleans for whether the answer was grounded in the text and free of hallucinations. This score is displayed directly to the user in the UI.

---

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

## Future Improvements
- Implement a vector database to cache frequently retrieved speeches and documents to save on search latency.
- Add advanced chunking and semantic ranking before context building.
- Fine-tune a smaller, faster open-source LLM specifically on Lee Kuan Yew's communication style.
