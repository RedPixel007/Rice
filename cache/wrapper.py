from functools import wraps
from cache.redis_cache import RedisCache

def fetch_from_cache(cache_name, cache_config):
    cache_conn = RedisCache(cache_config['redis'])
    ttl = cache_config['ttl']

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            cached_value = cache_conn.get_value(cache_name)
            print('this is value from cache: ', str(cached_value))
            if cached_value:
                return cached_value
            response = func(*args, **kwargs)
            cache_conn.set_value(cache_name, response, ttl)
            print('set value -> cache:', str(response))
            return response
        return wrapper
    return decorator