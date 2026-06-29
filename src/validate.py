import requests

def check_url(url):
    try:
        r = requests.get(url, timeout=5)
        return r.status_code
    except:
        return 0
