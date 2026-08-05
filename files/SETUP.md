# HexaML — Setup Guide

**You don't need to know anything about coding to follow this.** Just go step by step, in order, and don't skip ahead. If a step doesn't work, there's a fix for it right underneath — that's normal, not a sign you did something wrong.

**What you're building:** you'll upload a spreadsheet, and six AI agents will automatically build a machine learning model from it — and explain every decision they made, in plain English, on a webpage.

---

## The whole journey, at a glance

| Step | What you'll do | Time |
|---|---|---|
| 1 | Install a free program called Docker Desktop | 5 min |
| 2 | Get a free AI key from Google | 2 min |
| 3 | Download this project | 2 min |
| 4 | Paste your key into one file | 2 min |
| 5 | Open a "terminal" window | 1 min |
| 6 | Type one command and wait | 5–10 min (mostly waiting) |
| 7 | Open it in your browser and try it | — |

**Total: about 20 minutes**, most of it just waiting for a download.

---

## Words you'll see in this guide

You don't need to memorize these — just glance here if a word feels unfamiliar.

- **Terminal** — a plain window where you type text commands instead of clicking buttons. Looks old-fashioned, but you'll only ever type one line into it.
- **API key** — a long, random code that acts like a password, letting this project "talk to" Google's AI. Free to get, in Step 2.
- **Docker / container** — Docker is a free app that runs HexaML's pieces for you in the background, like little sealed boxes ("containers"), so you don't have to install anything else yourself.
- **CSV file** — a spreadsheet saved in plain text, like an Excel file exported to its simplest form. The columns are separated by commas.
- **localhost** — means "this computer," not a website. When you see `localhost:3000` later, that's you visiting an app running on your own machine, not the internet.
- **Repo (repository)** — just a fancy word for "project folder," usually hosted on GitHub.

---

## Step 1 of 7 — Install Docker Desktop

Docker is a free program. Once it's open and running, it quietly does all the technical work for you.

### If you use Windows
1. Go to **https://www.docker.com/products/docker-desktop/**
2. Click **Download for Windows**
3. Open the file you downloaded and click **Next** / **OK** through every screen (the default options are fine — don't change anything)
4. If it asks to restart your computer, let it
5. After restarting, open **Docker Desktop** from your Start menu
6. If it asks you to sign in, look for a small **"Skip"** or **"Continue without signing in"** link — click that instead

✅ **Success looks like:** a little whale icon appears near your clock (bottom-right corner) or in Docker's own window, and it's **green**, not orange or red.

> 😕 **Windows shows a blue box about "WSL 2"?** This is normal on a brand-new computer. Click the link it gives you, let it install something, restart your computer, then open Docker Desktop again. It'll work the second time.

### If you use a Mac
1. Go to **https://www.docker.com/products/docker-desktop/**
2. Click **Download for Mac**. If you're not sure which one (Apple Silicon vs Intel), click the  in the top-left corner of your screen → **About This Mac** → check the "Chip" line
3. Open the downloaded file and **drag the whale icon into the Applications folder**
4. Open **Docker** from your Applications folder (click **Open** if your Mac warns you about it)
5. Skip signing in if it asks

✅ **Success looks like:** a whale icon shows up at the top of your screen and stays still (not spinning).

---

## Step 2 of 7 — Get a free Google AI key

This lets the AI write plain-English explanations for you. It's free and doesn't ask for a credit card.

1. Go to **https://aistudio.google.com/apikey**
2. Sign in with any Google account (your regular Gmail account works fine)
3. Click **Create API key**
4. If asked, choose **Create API key in new project**
5. A long code appears that starts with `AIza`
6. Click the little copy icon next to it, then paste it into your Notes app / Notepad so you don't lose it

✅ **Success looks like:** you have a code saved somewhere that starts with `AIza`.

> 🔒 This code is like a password — don't share it publicly.
>
> 💡 **Don't want a Google account?** Totally fine — skip this whole step. HexaML still works perfectly, you'll just get simpler, non-AI-written explanations instead of Google's AI writing them for you.

---

## Step 3 of 7 — Download the project

1. Go to **https://github.com/pavan190602/hexaml**
2. Click the green **`<> Code`** button, then **Download ZIP**
3. Open your Downloads folder and find `hexaml-main.zip`
4. Unzip it:
   - **Windows:** right-click it → **Extract All** → click **Extract**
   - **Mac:** just double-click it
5. You should now see a regular folder named `hexaml-main`

✅ **Success looks like:** opening that folder shows other folders inside called `backend` and `frontend`, plus a file called `docker-compose.yml`.

---

## Step 4 of 7 — Add your key to the project

1. Inside the project folder, find the file called **`.env.example`**
2. Make a **copy** of it (right-click → Copy, then right-click empty space → Paste)
3. Rename the copy to exactly **`.env`** — just those four characters, nothing else
   - Windows might warn "the file could become unusable" when you remove `.example` — click **Yes**, that's expected
   - ⚠️ If you can't see file extensions (the `.example` part) at all: in File Explorer, click **View** at the top → **Show** → tick **File name extensions**
4. Right-click your new `.env` file → **Open with** → **Notepad** (Windows) or **TextEdit** (Mac)
5. Find this line:
   ```
   GEMINI_API_KEY=
   ```
6. Click right after the `=` sign and paste your key from Step 2, so it looks like this (no spaces, no quotation marks):
   ```
   GEMINI_API_KEY=AIzaSyD-your-actual-key-goes-right-here
   ```
7. Save the file (Ctrl+S or Cmd+S) and close it

✅ **Success looks like:** a file named `.env` (not `.env.example`) exists, with your key pasted into it.

> Skipped Step 2? Skip this step too — just still create the `.env` copy and leave everything blank.

---

## Step 5 of 7 — Open a terminal in the project folder

A terminal is just a plain window for typing commands. You'll type exactly **one command** in it, in the next step.

### Windows
1. Open the project folder in File Explorer
2. Click once inside the **address bar** at the top of the window (where the folder path is written)
3. Type `cmd` and press **Enter**
4. A black window pops up — that's your terminal, already pointed at the right folder

### Mac
1. Press `Cmd + Space`, type `terminal`, press **Enter** — a window opens
2. Type `cd` followed by **one space** (don't press Enter yet)
3. Drag the **project folder** from Finder straight onto the Terminal window — the folder's path types itself in
4. Press **Enter**

✅ **Success looks like:** a text window is open, and you haven't seen any error message yet.

---

## Step 6 of 7 — Start HexaML

Make sure Docker Desktop from Step 1 is **open** (check for the whale icon), then click into your terminal window and type exactly this, then press Enter:

```
docker compose up --build
```

Now wait. **The first time, this takes 5–10 minutes** — it's downloading and setting up everything HexaML needs. You'll see a wall of text scrolling by non-stop. **That's completely normal.** Go get a snack.

✅ **Success looks like:** the scrolling slows down and settles, and somewhere in the text you can spot words like `Uvicorn running` or `Application startup complete`.

⚠️ **Very important:** leave this terminal window open the whole time you're using HexaML. Closing it turns the app off immediately. It does **not** run in the background by itself.

> 😕 **"docker: command not found"** → Docker Desktop isn't open. Go open it, wait for the whale icon to turn green, then try the command again.
>
> 😕 **"port is already allocated"** → something else on your computer is using the same door (port). Restart your computer and try again — this fixes it almost every time.
>
> 😕 **Red error text partway through** → usually just a slow moment on the internet connection. Press `Ctrl + C` to stop, then type the same command again — it picks up where it left off instead of starting over.

---

## Step 7 of 7 — Try it out 🎉

The app does **not** open a window for you automatically — you do this last part yourself:

1. Open any web browser (Chrome, Edge, Safari — whichever you normally use)
2. In the address bar at the top (where you'd normally type a website), type exactly:
   ```
   http://localhost:3000
   ```
   and press Enter. Remember: `localhost` means "this computer," so this isn't a real website out on the internet — it's the app running on your own machine.
3. The HexaML dashboard appears. In the top-right corner, it should say `llm gemini` (or `llm fallback` if you skipped Step 2 — both are fine)

**Now run your first pipeline:**
4. In your project folder, open the **`examples/datasets`** folder — there are 4 ready-made example spreadsheets. Start with **`fruit_classification.csv`** (the AI learns to tell apples, oranges, bananas, and grapes apart — easy and fun to check)
5. Drag that file onto the box on the dashboard that says **"Drop a CSV here"**
6. In the dropdown that appears, pick **`fruit`** — that's the column the AI will learn to predict
7. Click the blue **Run the pipeline** button
8. Watch six little circles light up one at a time, over 2–4 minutes: EDA → Feature Engineer → Model Selector → Optimizer → Deploy → Monitor
9. When it's done, scroll down — you'll see a comparison of different AI models, some charts, and a full explanation for every decision. Click **"show reasoning"** under any step to read the AI's explanation of why it did what it did

**Try the other examples too** — `examples/README.md` lists all four (students passing exams, customers cancelling, house prices) and which column to pick for each.

**Want to try your own data?** Any spreadsheet saved as `.csv` with column names in the first row works — just drag it in instead, and pick whichever column you want the AI to predict.

---

## Turning it off and back on

- **To stop:** click into the terminal window from Step 6 and press `Ctrl + C`. Wait a few seconds for it to shut down cleanly.
- **To start again later:** open a terminal in the project folder (Step 5) and type `docker compose up` (you can leave off `--build` this time — it'll start in seconds, and your past runs are still saved).
- **To wipe everything and start completely fresh:** type `docker compose down -v` instead.

---

## Questions you might have

**Do I have to pay for anything?**
No. Docker Desktop is free, the Google AI key is free with no credit card, and everything runs on your own computer.

**Is my data sent anywhere?**
Your spreadsheet stays on your computer the whole time. Only short text summaries (like "1215 rows, 2 columns have missing values") get sent to Google's AI so it can write an explanation. If your data is private or sensitive, just skip Step 2 entirely — the app still works, minus the AI-written explanations.

**It says `llm fallback` instead of `llm gemini` — did I mess up?**
Probably just a small mismatch. Double check: the file is named exactly `.env` (Notepad sometimes secretly saves it as `.env.txt` — turn on file extensions to check), there are no spaces around the `=` sign, and you stopped (`Ctrl + C`) and restarted `docker compose up` after editing the file.

**One of the six steps shows "failed" — what do I do?**
Click on that run in the "Run history" list on the left — it'll show you exactly which step failed and why in plain text. The most common reason: the spreadsheet's target column only has one repeated value, so there's nothing for the AI to predict. Try a different column or a different file.

**The AI explanations stopped working partway through the day**
Google's free AI key allows a limited number of uses per day, resetting at midnight (Pacific time). HexaML keeps working regardless — it just switches to simpler, non-AI explanations until the reset.

**I want to completely remove this from my computer**
Run `docker compose down -v` in the project folder, delete the folder itself, then uninstall Docker Desktop the same way you'd uninstall any other program.

---

## For developers (optional — skip if this isn't you)

Prefer to skip Docker and run things directly?

```bash
cd backend
python -m venv .venv && source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m app.run_local ../examples/datasets/customer_churn.csv --target churn
```

Or run the API and dashboard as separate dev servers:

```bash
# terminal 1
cd backend && uvicorn app.main:app --reload
# terminal 2
cd frontend && npm install && npm run dev    # http://localhost:5173
```

Every completed run also drops a standalone, deployable model API into `backend/artifacts/<run_id>/deploy/` — `docker build` that folder (or `uvicorn serve:app --port 8080` inside it) and you have a prediction service on port 8080. Test it with the bundled client and example payloads:

```bash
python examples/client.py examples/predict_requests/fruit.json
```

**Configuration reference** (environment variables, set in `.env`):

| Variable | Default | Effect |
|---|---|---|
| `GEMINI_API_KEY` | empty | Free-tier LLM explanations (aistudio.google.com/apikey) |
| `GROQ_API_KEY` | empty | Alternative free LLM provider (console.groq.com) |
| `ANTHROPIC_API_KEY` | empty | Claude as the LLM provider (paid) |
| `GEMINI_MODEL` | `gemini-2.5-flash` | Free-tier-eligible Gemini model |
| `GROQ_MODEL` | `llama-3.3-70b-versatile` | Groq model |
| `ANTHROPIC_MODEL` | `claude-sonnet-4-6` | Claude model |
| `OPTUNA_TRIALS` | `15` | Hyperparameter tuning budget per run (lower = faster) |

Provider priority when multiple keys are set: Anthropic → Gemini → Groq.
