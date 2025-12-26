def offline_rerank(products, click_data):
    return sorted(
        products,
        key=lambda p: click_data.get(p["id"], 0),
        reverse=True
    )
