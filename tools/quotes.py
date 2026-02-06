import requests

def get_quote():

    url = "https://zenquotes.io/api/random"
    r = requests.get(url).json()[0]

    return {
        "content": r["q"],
        "author": r["a"]
    }
