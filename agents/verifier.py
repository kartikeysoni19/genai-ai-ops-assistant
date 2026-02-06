def verify(data):

    missing = []

    if "weather" not in data:
        missing.append("weather")

    if "github" not in data:
        missing.append("github")

    return data, missing
