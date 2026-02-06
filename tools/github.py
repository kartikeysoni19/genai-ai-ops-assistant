import requests
import os

def search_repo(query):

    token = os.getenv("GITHUB_TOKEN")

    headers = {
        "Authorization": f"token {token}"
    }

    url = f"https://api.github.com/search/repositories?q={query}&sort=stars"

    r = requests.get(url, headers=headers).json()["items"][:3]

    return [
        {
            "name": repo["full_name"],
            "stars": repo["stargazers_count"],
            "desc": repo["description"]
        }
        for repo in r
    ]
