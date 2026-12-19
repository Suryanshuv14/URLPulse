import requests
import time
from functools import wraps
import json

def response_time(function):
    @wraps(function)
    def wrappper(*args, **kwargs):
        start_time = time.perf_counter()

        stat_code = function(*args, **kwargs)

        duration = (time.perf_counter() - start_time) * 1000

        url = args[0] if args else kwargs["url"]

        print (f"ULR : {url}")
        print (f"Status : {stat_code}")
        print (f"Response Time : {duration:.2f} ms")
        return stat_code, duration
    return wrappper

@response_time
def send_response(url : str):
    reponse = requests.get(url,timeout=3)
    return (reponse.status_code)



def load_urls(file_path: str) -> list[str]:
    with open(file_path, 'r', encoding='utf-8') as file:
        data = json.load(file)

    return data["urls"]
    pass

urls = load_urls("urls.json")
print(urls)