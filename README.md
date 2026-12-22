# 🚦 Traffic Optimizer

A Gradio app that shows when a junction is congested and suggests ways to improve the traffic flow.

## Features

- Finds the busiest hour and day and the times when heavy traffic is most common
- Interactive charts by hour and by day
- AI-written suggestions based on the figures

## How it works

The input is a CSV with vehicle counts taken every 15 minutes. pandas calculates the summary, Plotly draws the charts, and a language model on Groq writes suggestions from the summary.

Required columns: `Time` (such as 05:45:00 PM), `Day of the week`, `CarCount`, `BikeCount`, `BusCount`, `TruckCount`, `Total` and `Traffic Situation`.

## Getting started

You need Python 3.11 or newer.

```bash
git clone https://github.com/Aamirk4560/traffic-optimizer.git
cd traffic-optimizer
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env      # then add your API key to .env
python app.py
```

The app opens at http://localhost:7860.

## API key

The key is read from an environment variable and is never stored in the code.

| Variable | Required | Description |
|---|---|---|
| `GROQ_API_KEY` | Yes | Create one at https://console.groq.com/keys |
| `GROQ_MODEL` | No | Another [Groq model](https://console.groq.com/docs/models). The default is `openai/gpt-oss-20b` |

- **On your computer:** put the key in `.env`. Git ignores this file, so it is not uploaded.
- **On Hugging Face Spaces:** open the Space's **Settings**, then **Variables and secrets**, and add a **secret** named `GROQ_API_KEY`.

## Project structure

| File | Purpose |
|---|---|
| `app.py` | Gradio interface |
| `analysis.py` | Summary and charts |
| `llm.py` | Groq API wrapper |
| `data/` | Two sample datasets, one and two months long |
| `test_analysis.py`, `test_llm.py` | Tests |
| `.env.example` | Template for the API key |

## Tests

```bash
pip install pytest
python -m pytest
```

The tests need no API key and make no paid requests.

## Author

Aamir Ali ([@Aamirk4560](https://github.com/Aamirk4560))
