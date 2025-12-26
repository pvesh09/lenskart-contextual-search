import pandas as pd
from app.ai.embeddings import generate_embedding

def load_products(csv_path: str):
    df = pd.read_csv(csv_path)

    products = []
    embeddings = []

    for _, row in df.iterrows():
        product = {
            "id": int(row["id"]),
            "title": row["title"],
            "description": row["description"],
            "category": row["category"],
            "brand": row["brand"],
            "price": float(row["price"]),
            "rating": float(row["rating"]),
        }

        searchable_text = (
            f"{product['title']} "
            f"{product['description']} "
            f"{product['category']} "
            f"{product['brand']}"
        )

        embedding = generate_embedding(searchable_text)

        products.append(product)
        embeddings.append(embedding)

    return products, embeddings
