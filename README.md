# HexaML — Six Agents. Zero-Touch ML Engineering.

![Python](https://img.shields.io/badge/python-3.12-blue)
![LangGraph](https://img.shields.io/badge/orchestration-LangGraph-8A2BE2)
![FastAPI](https://img.shields.io/badge/api-FastAPI-009688)
![React](https://img.shields.io/badge/dashboard-React%2018-61DAFB)
![Docker](https://img.shields.io/badge/deploy-Docker%20Compose-2496ED)
![License](https://img.shields.io/badge/license-MIT-green)

## What is this?

**Hexa = six.** You give HexaML a spreadsheet, and six AI agents team up to build a prediction machine from it — and explain every choice they made, in plain English.

Imagine a spreadsheet of students: hours studied, hours slept, classes missed, and whether they passed the exam. Drop it into HexaML, click one button, and a team of six AI helpers goes to work:

| | Agent | Its job, simply put |
|---|---|---|
| 🔍 | **The Detective** (EDA) | Studies your data — how big is it, what's missing, what looks weird, what seems connected to the answer |
| 🧹 | **The Cleaner** (Feature Engineer) | Fixes the messy parts — fills gaps, throws out useless columns, converts words into numbers a computer can learn from |
| 🏁 | **The Referee** (Model Selector) | Makes four different learning methods compete on your data and picks the fair winner |
| 🎛️ | **The Tuner** (Optimizer) | Twists the winner's settings dozens of times to squeeze out extra accuracy |
| 📦 | **The Shipper** (Deploy) | Packs the finished model into its own mini-app, so anything can ask it for predictions |
| 🚨 | **The Guard** (Monitor) | Keeps watch for the data changing over time, and warns when the model needs re-training |

A few minutes later you get: the finished prediction model, a scoreboard showing which method won and why, charts, and a **"show reasoning"** button under every step — so it's not a black box, it's a glass box.

**No coding needed to use it.** If you can drag a file into a webpage, you can run this.

<!-- demo.gif goes here: dashboard run rail going live -->

## Try it in 3 steps

1. **Set it up** — follow the **[step-by-step Setup Guide](SETUP.md)**. It assumes you've never done anything like this before. ~20 minutes.
2. **Grab an example** — the [`examples/datasets/`](examples/) folder has four ready-made spreadsheets, from "guess the fruit" (easy and fun) to a realistic messy customer dataset.
3. **Drag, pick, click** — drag a CSV into the dashboard, pick the column to predict, click **Run the pipeline**, and watch the six agents light up.

## What's in the box

```
examples/         ← 4 sample datasets + prediction examples + a test client. Start here!
SETUP.md          ← beginner-proof setup guide
backend/          ← the brains: API + the six agents
frontend/         ← the dashboard you see in the browser
docker-compose.yml← one command starts everything
```

---

# For engineers 👇

Everything below is the technical story — how it's built and why.

## Architecture

```
React dashboard ──▶ FastAPI gateway ──▶ LangGraph orchestrator (LLM · state machine · RAG memory)
                                              │ dispatches
        ┌──────────────┬──────────────┬───────┴──────┬──────────────┬──────────────┐
     EDA Agent   Feature Engineer  Model Selector  Optimizer     Deploy Agent   Monitor Agent
     profile         encode          compare        Optuna TPE    FastAPI+Docker  PSI drift
     stats·types     scale·impute    rank·SHAP      HPO           artifacts       alerts·retrain
        └──────────────┴──────────────┴──────────────┴──────────────┴──────────────┘
                shared bus:  MLflow · Redis queue · PostgreSQL · Vector DB (RAG)
```

## The six agents, precisely

| # | Agent | Implementation |
|---|-------|----------------|
| 01 | **EDA** | Profiles rows/columns/dtypes, missing values, IQR outliers, skew, target balance, target correlations. Auto-infers classification vs regression. |
| 02 | **Feature Engineer** | Leakage-safe sklearn `ColumnTransformer`: median/most-frequent imputation, standard scaling, one-hot for low-cardinality categoricals, ordinal for high-cardinality. Drops constants, identifiers, >40%-missing columns, rows with missing targets. Logs every decision with its reason. |
| 03 | **Model Selector** | Trains logistic/ridge, random forest, gradient boosting, XGBoost. 3-fold CV comparison + holdout metrics, SHAP feature importance when available. |
| 04 | **Optimizer** | Optuna TPE (Bayesian) tuning of the winner. Keeps baseline hyperparameters if no trial beats them — never ships a worse model than it started with. |
| 05 | **Deploy** | Saves the tuned pipeline and generates a standalone `serve.py` (FastAPI), `Dockerfile`, `requirements.txt`, `meta.json` — `docker build`-ready. |
| 06 | **Monitor** | PSI drift per feature against the training baseline, prediction-distribution stats, retraining trigger at PSI ≥ 0.2. Writes a lesson back into the RAG store so future runs get smarter. |

Before acting, every agent retrieves ML best practices from a Chroma knowledge base (RAG); after acting, it asks an LLM to explain its decisions. Supports **Gemini (free tier), Groq (free tier), or Claude** — set any one key. **No API key? Everything still runs** — explanations fall back to deterministic templates.

## Quick start (engineers)

```bash
git clone https://github.com/pavan190602/hexaml.git
cd hexaml
cp .env.example .env          # optionally add GEMINI_API_KEY (free)
docker compose up --build
```

| Service | URL |
|---|---|
| Dashboard | http://localhost:3000 |
| API (OpenAPI docs) | http://localhost:8000/docs |
| MLflow | http://localhost:5000 |

Or the identical pipeline with zero services (SQLite, no Docker):

```bash
cd backend && pip install -r requirements.txt
python -m app.run_local ../examples/datasets/customer_churn.csv --target churn
```

Test a deployed model with the bundled client:

```bash
python examples/client.py examples/predict_requests/churn_customer.json
```

## Engineering decisions worth noting

- **LangGraph state machine** — agents are graph nodes over a shared typed state; a conditional edge after every node short-circuits to a failure terminal instead of cascading a broken state downstream.
- **Redis + RQ worker** — training executes in a separate worker container so a 10-minute job never blocks the API. Without `REDIS_URL`, runs fall back to FastAPI background tasks for friction-free local dev.
- **Provider-agnostic LLM layer** — Gemini, Groq, or Claude behind one interface, auto-selected by whichever key is set, with 429-aware retry for free-tier rate limits.
- **Graceful degradation everywhere** — the LLM, MLflow, Chroma, and SHAP are all optional at runtime. The ML pipeline is never blocked by an integration being down.
- **Leakage discipline** — all preprocessing is fitted on the training split only, inside the pipeline, so CV and holdout numbers are honest.
- **Postgres as the source of truth** — every stage persists status/summary/explanation/data the moment it finishes; the dashboard just polls. Kill the browser mid-run and nothing is lost.
- **Self-improving via RAG** — completed runs write lessons (best model, metrics, HPO delta) into the vector store the orchestrator consults on the next run.

## Stack

`Python 3.12` `FastAPI` `LangGraph` `Gemini / Groq / Claude` `scikit-learn` `XGBoost` `Optuna` `SHAP` `MLflow` `Redis + RQ` `PostgreSQL + SQLAlchemy` `ChromaDB` `React 18` `Vite` `Recharts` `Docker Compose`

## Repo layout

```
examples/
  datasets/             4 sample CSVs (fruit, students, churn, houses)
  predict_requests/     matching JSON payloads for deployed models
  client.py             tiny test client for a deployed model
backend/
  app/
    main.py             FastAPI gateway
    worker.py           RQ worker (queued training runs)
    run_local.py        zero-service CLI mode
    orchestrator/graph.py  LangGraph wiring + error routing
    agents/             the six agents
    llm.py              multi-provider LLM client (Gemini/Groq/Claude)
    knowledge.py        Chroma RAG store — seeded + self-updating
    tracking.py         MLflow wrapper
    db.py               SQLAlchemy models (Postgres / SQLite)
frontend/
  src/App.jsx           dashboard shell
  src/components/       RunRail (live agent trace) · Results
docker-compose.yml      api · worker · frontend · postgres · redis · mlflow
SETUP.md                beginner-proof setup guide
```

## License

MIT
