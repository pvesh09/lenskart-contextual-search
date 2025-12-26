import queue

# Asynchronous in-memory event queue
event_queue = queue.Queue()

def track_event(event: dict):
    """
    Push user behavior events asynchronously.
    Expected event format:
    {
        "type": "click",
        "product_id": int,
        "user_id": str
    }
    """
    event_queue.put(event)
