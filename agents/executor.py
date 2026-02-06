from tools.weather import get_weather
from tools.github import search_repo
from tools.quotes import get_quote

def execute(plan):

    results = {}

    for step in plan["steps"]:

        if step["tool"] == "weather":
            results["weather"] = get_weather(step["city"])

        if step["tool"] == "github":
            results["github"] = search_repo(step["query"])

        if step["tool"] == "quote":
            results["quote"] = get_quote()

    return results
