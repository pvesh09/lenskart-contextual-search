from collections import defaultdict

query_counts = defaultdict(int)

def track_query(query: str):
    query_counts[query.lower()] += 1

def get_top_queries():
    return sorted(
        query_counts.items(),
        key=lambda x: x[1],
        reverse=True
    )
