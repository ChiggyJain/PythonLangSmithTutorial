# Python LangSmith Tutorial

This repository contains a series of Python scripts demonstrating various concepts in LangChain and LangSmith, focusing on building AI applications with large language models (LLMs).

## Overview

The tutorials progress from basic LLM interactions to advanced patterns like Retrieval-Augmented Generation (RAG), agents, and graph-based workflows. Each script builds upon the previous ones, showcasing best practices for observability and tracing with LangSmith.

## Prerequisites

- Python 3.8+
- OpenAI API key (set in `.env` file)
- WeatherStack API key (for agent example)

## Installation

1. Clone this repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Create a `.env` file with your API keys:
   ```
   OPENAI_API_KEY=your_openai_key_here
   LANGCHAIN_API_KEY=your_langsmith_key_here
   LANGCHAIN_TRACING_V2=true
   LANGCHAIN_PROJECT=your_project_name
   ```

## Tutorials

### 1_simple_llm_call.py
Demonstrates a basic LLM call using LangChain's expression language (LCEL). Shows how to:
- Set up a ChatOpenAI model
- Create a simple prompt template
- Chain prompt → model → output parser
- Invoke the chain with a question

### 2_sequential_chain.py
Introduces sequential chaining where the output of one LLM call becomes the input for another. Features:
- Two-step pipeline: generate detailed report → summarize into 5 pointers
- Configuration for LangSmith tracing with custom run names and metadata

### 3_rag_v1.py
Basic Retrieval-Augmented Generation (RAG) implementation. Includes:
- PDF document loading and text splitting
- Vector embeddings using OpenAI's text-embedding-3-small
- FAISS vector store for similarity search
- Context-aware question answering

### 3_rag_v2.py
Enhanced RAG with LangSmith tracing. Adds:
- `@traceable` decorators on key functions (load_pdf, split_documents, build_vectorstore)
- Detailed observability for the RAG pipeline setup and query process

### 3_rag_v4.py
Advanced RAG with intelligent caching. Features:
- SHA256-based fingerprinting of PDFs and parameters
- Automatic index caching to avoid rebuilding unchanged vector stores
- Traced index loading and building operations
- CLI interface for interactive querying

### 4_agent.py
Demonstrates building an AI agent with tools using the ReAct pattern. Shows:
- Custom tool creation (weather API integration)
- Integration with DuckDuckGo search tool
- Agent setup with LangChain's create_react_agent
- AgentExecutor for running multi-step reasoning tasks

### 5_langgraph.py
Introduces LangGraph for orchestrating complex workflows. Implements:
- Parallel evaluation of an essay across multiple dimensions (language, analysis, clarity)
- Typed state management with annotations
- Structured output parsing with Pydantic
- Fan-out/fan-in pattern for aggregating results

## Additional Files

- `requirements.txt`: Complete list of Python dependencies
- `testduckgosearch.py`: Simple test script for DuckDuckGo search integration

## Usage

Run any script directly with Python:

```bash
python 1_simple_llm_call.py
```

For RAG examples, ensure you have a PDF file named `islr.pdf` in the project directory (or modify the PDF_PATH variable).

## LangSmith Integration

All scripts are designed to work with LangSmith for observability:
- Set up your LangSmith account at [langsmith.com](https://langsmith.com)
- Configure environment variables as shown in the installation section
- View traces and debug your LLM applications in the LangSmith dashboard
