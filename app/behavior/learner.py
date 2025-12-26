from collections import defaultdict
from app.behavior.events import event_queue

# user_id -> product_id -> click count
user_clicks = defaultdict(lambda: defaultdict(int))

def process_events():
    while not event_queue.empty():
        event = event_queue.get()

        if event["type"] == "click":
            user = event["user_id"]
            product = event["product_id"]
            user_clicks[user][product] += 1

def get_user_boost(user_id: str, product_id: int):
    return user_clicks[user_id].get(product_id, 0)
