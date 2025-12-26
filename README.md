# Lenskart AI-Powered Contextual Search Platform

## Overview
Traditional keyword-based search systems fail to understand user intent, context, and behavioral signals.
This project implements an AI-powered contextual search system for a product catalog using semantic
understanding, user behavior tracking, and continuous learning to improve search relevance over time.

The solution is built as a production-oriented backend system, focusing on modularity, scalability,
and explainability rather than UI.

---

## System Design
The system is implemented as a modular FastAPI backend with the following components:

- Product ingestion pipeline
- Semantic embedding generation
- Vector-based semantic search (FAISS)
- Asynchronous user behavior tracking
- Learning-based ranking improvement
- Explainable AI layer
- Analytics and bonus feature modules

Each component is separated by responsibility to ensure maintainability and extensibility.

---

## Features Implemented

### Core Features
- Natural language semantic search
- Product ingestion and normalization
- Vector similarity search using FAISS
- Asynchronous user behavior tracking
- Learning from user interactions
- Explainable AI-assisted search results

### Bonus Features (All Implemented)
- Personalized search per user
- Query analytics
- Offline batch re-ranking
- Multi-language search support

---

## Product Ingestion Pipeline
- Accepts product data in CSV format
- Normalizes product fields such as title, description, category, brand, price, and rating
- Generates semantic embeddings for searchable text
- Designed as a reusable, non-hardcoded ingestion pipeline

---

## Semantic Search Engine
- User queries are converted into semantic embeddings
- FAISS vector index retrieves semantically similar products
- Ranking is based on semantic relevance and learning signals
- Supports natural language queries instead of keyword matching

---

## User Behavior Tracking & Learning
- User interactions (click events) are captured asynchronously using an event queue
- Events are processed without blocking API requests
- Click frequency is used as a learning signal
- Products with higher interaction signals receive ranking boosts
- Ranking improves continuously as more usage data is collected

---

## Explainable AI
Each search result includes an explanation describing:
- The semantic relevance between the query and the product
- Any ranking boost applied due to user interaction history

This ensures transparency and avoids black-box decision-making.

---

## Bonus Features Explained

### Personalized Search
- Search results are personalized using a user_id
- Different users receive different rankings based on their interaction history

### Query Analytics
- Tracks popular search queries
- Exposes analytics via a backend API endpoint

### Offline Batch Re-Ranking
- Includes support for offline re-ranking based on historical interaction data
- Simulates periodic (batch) ranking updates

### Multi-Language Search
- Non-English queries are automatically translated to English
- Semantic search is performed on translated queries
- Enables multilingual support without modifying core logic

---

## API Endpoints

GET /  
Health check endpoint

GET /products  
Returns all ingested products

GET /search?query=...&user_id=...  
Semantic search with personalization and explainability

POST /click?product_id=...&user_id=...  
Records user click events for learning

GET /analytics/queries  
Returns popular search queries

---

## Setup Instructions

### Prerequisites
- Python 3.9 or higher
- Git

### Installation
Clone the repository:
git clone <your-github-repo-url>
cd lenskart-contextual-search

Create virtual environment:
python -m venv venv

Activate virtual environment:

Windows:
venv\Scripts\activate

Mac/Linux:
source venv/bin/activate

Install dependencies:
pip install -r requirements.txt

---

## Steps to Run Locally

Start the server:
uvicorn app.main:app --reload

Open in browser:
http://127.0.0.1:8000

Swagger API documentation:
http://127.0.0.1:8000/docs

---

## Assumptions & Dependencies

### Assumptions
- Product data fits in memory (demo-scale dataset)
- Event queue is in-memory and simulates a message broker
- Learning logic is heuristic-based as allowed by assignment guidelines

### Dependencies
- FastAPI
- Uvicorn
- Pandas
- Sentence-Transformers
- FAISS
- Deep-Translator
- NumPy

---

## Learning & Ranking Logic
- User clicks are captured asynchronously
- Click frequency acts as a learning signal
- Ranking is dynamically adjusted based on interaction history
- Learning logic is explainable and deterministic

---

## Future Improvements
- Persistent storage for analytics and events
- Advanced learning-to-rank models
- Real-time analytics dashboard
- Distributed vector databases for large-scale deployment
- Authentication and user profiling

---

## Conclusion
This project demonstrates a production-oriented AI-powered search system that combines semantic
understanding, behavioral learning, personalization, and explainability. The design aligns closely
with modern e-commerce search platforms and fulfills all core and optional requirements of the
assignment.
