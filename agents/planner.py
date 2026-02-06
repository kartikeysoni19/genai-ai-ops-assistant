import json
import re
from llm.groq_client import ask

def plan(task):

    prompt = f"""
You are a planner agent.

Decide if tools are needed.

Rules:

1. If task is general knowledge or chit-chat → return:

{{ "steps": [], "direct_answer": true }}

2. If task asks about weather → add weather tool.
3. If task asks about github or repositories → add github tool.
4. If user asks for quote or motivation → add quote tool


User task: {task}

Return ONLY valid JSON.

Examples:

{{ "steps": [], "direct_answer": true }}

or

{{
 "steps":[
   {{"tool":"weather","city":"Delhi"}},
   {{"tool":"github","query":"python"}}
 ],
 "direct_answer": false
}}
"""

    result = ask(prompt)

    match = re.search(r"\{[\s\S]*\}", result)

    if not match:
        raise Exception("Planner failed")

    return json.loads(match.group())
