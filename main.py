from dotenv import load_dotenv
from agents.planner import plan
from agents.executor import execute
from agents.verifier import verify
from llm.groq_client import ask
from rich import print

load_dotenv()

def main():

    task = input("\nAsk me anything 👉 ")

    print("\n👋 Hi! Happy to help you.\n")

    planner_output = plan(task)

    # DIRECT LLM ANSWER (no tools)
    if planner_output.get("direct_answer"):

        reply = ask(task)

        print("[bold cyan]💬 Answer[/bold cyan]\n")
        print(reply)
        print("\n✅ Done.\n")
        return

    # TOOL FLOW
    steps = planner_output["steps"]

    data = execute({"steps": steps})
    final, missing = verify(data)

    print("[bold cyan]==============================[/bold cyan]")
    print("[bold cyan]        RESULTS         [/bold cyan]")
    print("[bold cyan]==============================[/bold cyan]\n")

    if "weather" in final:
        w = final["weather"]
        print("[bold yellow]🌤 Weather Report[/bold yellow]")
        print(f" City        : {w['city']}")
        print(f" Temperature : {w['temp']} °C")
        print(f" Condition   : {w['condition']}\n")

    if "github" in final:
        print("[bold green]⭐ Top GitHub Repositories[/bold green]\n")
        for i, repo in enumerate(final["github"], 1):
            print(f"{i}. {repo['name']}")
            print(f"   ⭐ Stars : {repo['stars']}")
            print(f"   📄 About : {repo['desc']}\n")

    if "quote" in final:
        q = final["quote"]
        print("💡 Quote of the moment\n")
        print(f"“{q['content']}”")
        print(f"— {q['author']}\n")


    print("✅ Done.\n")

if __name__ == "__main__":
    main()
