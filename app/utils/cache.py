from redis import Redis
import json

redis_client = Redis(
    host="localhost",
    port=6379,
    db=0,
    decode_responses=True
)


def set_cache(key, value, expire=300):
    redis_client.set(
        key,
        json.dumps(value),
        ex=expire
    )


def get_cache(key):
    data = redis_client.get(key)

    if data:
        return json.loads(data)

    return None


def delete_cache(key):
    redis_client.delete(key)