GenAI AI Ops Assistant (CLI)

An AI Operations Assistant that runs locally via CLI.
It can answer general questions, fetch live weather, search GitHub repositories, and provide motivational quotes.

________________________________________

🚀 Features
•	Multi-agent architecture: Planner → Executor → Verifier
•	Real-time Weather API integration
•	GitHub Repository Search
•	Random motivational quotes
•	Structured CLI output

________________________________________

📁 Project Structure
genai-ai-ops-assistant/
│
├── agents/
│   ├── planner.py
│   ├── executor.py
│   └── verifier.py
│
├── tools/
│   ├── weather.py
│   ├── github.py
│   └── quotes.py
│
├── llm/
│   └── groq_client.py
│
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md

________________________________________

🔌 APIs Used
API	Purpose	Key Required
Groq LLM	Reasoning + conversation	✅ Yes
OpenWeather	Live weather	✅ Yes
GitHub REST API	Top repositories	✅ Yes
ZenQuotes	Random quotes	❌ No

________________________________________

⚙️ Setup Instructions
1. Clone Repository
git clone https://github.com/kartikeysoni19/genai-ai-ops-assistant.git
cd genai-ai-ops-assistant

3. Create Virtual Environment
python -m venv venv
Activate:
Windows
venv\Scripts\activate
Mac/Linux
source venv/bin/activate

5. Install Dependencies
pip install -r requirements.txt

7. Configure Environment Variables
   
Copy the example:
cp .env.example .env

Add your API keys:
GROQ_API_KEY=<your_groq_key>
OPENWEATHER_API_KEY=<your_openweather_key>
GITHUB_TOKEN=<your_github_token>
⚠ Never commit .env to GitHub.

9. Run Application
python main.py
________________________________________

🧪 Example Commands
Show weather in Delhi and top python repos
Give me a quote
Do you know God Ganesh
________________________________________
📊 Sample Output
👋 Hi! Happy to help you.

🌤 Weather Report
 City        : Delhi
 Temperature : 22°C
 Condition   : clear sky

⭐ Top GitHub Repositories
1. python/cpython
2. vinta/awesome-python

💡 Quote of the moment
"Dream big and dare to fail."
— Norman Vaughan
________________________________________
🔐 Security
•	API keys stored in .env
•	.env ignored via .gitignore
•	Only .env.example is committed
________________________________________
🛠 Tech Stack
•	Python 3
•	Groq SDK
•	Requests
•	Rich (CLI formatting)
•	python-dotenv
