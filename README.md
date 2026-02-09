# Space Mission Assistant

## Tasks

1. Guardrail: Don’t allow questions about military secrets or classified tech. 
2. Vector store: Store snippets about historical space missions, astronauts, spacecraft specs. 
3. WebSearchTool: Live updates, e.g., new discoveries, telescope results. 
4. Calculator: Compute durations, distances, fuel usage, orbital periods, etc.

## Setup
Clone the repo and create a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```
## Install dependencies:

```bash
pip install -r requirements.txt
```

Add environment variables:
Create a .env file in the project root:

```bash
OPENAI_API_KEY=your_openai_api_key
```

Run
```bash
streamlit run app.py
```
Open the URL printed in your terminal (usually http://localhost:8501).