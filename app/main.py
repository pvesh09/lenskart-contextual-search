from fastapi import FastAPI

from app.ingestion.ingest import load_products
from app.ai.embeddings import generate_embedding
from app.ai.translate import translate_to_english
from app.ai.explanation import generate_explanation

from app.search.semantic_search import SemanticSearchEngine

from app.behavior.events import track_event
from app.behavior.learner import process_events, get_user_boost
from app.behavior.analytics import track_query, get_top_queries

app = FastAPI(title="Lenskart AI Contextual Search")

# Load data once at startup
products, embeddings = load_products("data/products.csv")
search_engine = SemanticSearchEngine(embeddings)

@app.get("/")
def root():
    return {"message": "API is running"}

@app.get("/products")
def get_products():
    return products

@app.get("/search")
def search(query: str, user_id: str = "anonymous"):
    # Track analytics
    track_query(query)

    # Multilingual support
    translated_query = translate_to_english(query)

    # Generate query embedding
    query_embedding = generate_embedding(translated_query)

    # Semantic search (NOW WITH DISTANCES)
    indices, distances = search_engine.search(query_embedding)

    # Process async user behavior
    process_events()

    results = []
    for idx, dist in zip(indices, distances):
        product = products[idx]
        boost = get_user_boost(user_id, product["id"])

        explanation = generate_explanation(
            query=query,
            distance=dist,
            click_boost=boost
        )

        results.append({
            **product,
            "click_boost": boost,
            "explanation": explanation
        })

    # Personalized + learning-based ranking
    results.sort(key=lambda x: x["click_boost"], reverse=True)

    return {
        "query": query,
        "user_id": user_id,
        "results": results
    }

@app.post("/click")
def click(product_id: int, user_id: str):
    track_event({
        "type": "click",
        "product_id": product_id,
        "user_id": user_id
    })
    return {"status": "click recorded"}

@app.get("/analytics/queries")
def analytics():
    return get_top_queries()
