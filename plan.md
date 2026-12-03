# 16-Week AI Engineer Plan

By week 16, ship two deployed LLM portfolio projects and start applying for application-side AI engineering roles.

- **Target roles:** AI Engineer, AI Application Developer, LLM Engineer, Junior AI Developer, Software Engineer (AI)
- **Time:** 1 to 2 hours a day, about 10 hours a week
- **Machine:** MacBook Air (Apple Silicon), VS Code, Homebrew
- **Repo:** one GitHub repo, `ai-engineer-journey`, with a folder per week

## Rules

1. Push to GitHub at least once a week.
2. Use AI coding tools, but understand every line before you commit it.
3. Skip ML math and model training for now.
4. Log what you learned each week in `LEARNING_LOG.md`.

---

## Week 1: Setup and Python basics

Goal: a working Python setup, venvs, files and JSON, and a first API call, all pushed to GitHub.

### Day 1: Set up your tools
- [ ] Check `python3 --version` and `git --version`; if Python is below 3.12, run `brew install python@3.13`
- [ ] Set your Git name and email, and set the default branch to `main`
- [ ] Install the Python and Pylance extensions in VS Code, and the `code` command
- [ ] Create `~/Developer/ai-engineer-journey/week-01`, run `git init`, add a README with this plan
- [ ] Create the GitHub repo and push your first commit

### Day 2: Virtual environments and pip
- [ ] `python3 -m venv .venv`, activate it, `pip install requests`
- [ ] `pip freeze > requirements.txt`; add `.venv/` to `.gitignore`
- [ ] Delete `.venv` and rebuild it from `requirements.txt` (like `composer.json` and `vendor/`)

### Day 3: Core Python review
- [ ] Lists, dicts, sets, comprehensions, f-strings, functions, `*args` and `**kwargs`
- [ ] Write `basics.py` with 10 small functions (word count, merge dicts, filter evens)

### Day 4: Modules and structure
- [ ] Imports, `if __name__ == "__main__":`, basic `argparse`
- [ ] Move Day 3 functions into `utils.py` and call them from `main.py` with arguments

### Day 5: Files and JSON
- [ ] `with open(...)`, `pathlib`, `json.load` and `json.dump`
- [ ] Build a contacts tool with `add`, `list` and `search` that saves to `contacts.json`

### Day 6: First API call
- [ ] Call the Open-Meteo API (no key) with `requests.get()`; check `status_code`, parse `.json()`
- [ ] Write `weather.py` that saves the forecast to a timestamped JSON file
- [ ] Wrap the call in `try/except requests.RequestException`

### Day 7: Review and push
- [ ] Write the `week-01/` README: what each script does and how to run it
- [ ] Add a `LEARNING_LOG.md` entry: 3 things learned, 1 thing that confused you
- [ ] Explain every line out loud; rewrite any you can't explain

Resources: [Python Tutorial](https://docs.python.org/3/tutorial/) chapters 4 to 7, [venv docs](https://docs.python.org/3/library/venv.html)

---

## Weeks 2 to 3: Solid Python

Goal: clean, typed, async Python, and turn the Week 1 weather script into a proper project.

### Week 2: Errors, classes, type hints
- [ ] Exceptions: `try/except/else/finally`, raising your own, custom exception classes
- [ ] Classes: `__init__`, methods, inheritance, `@dataclass`, `@property`
- [ ] Type hints: `list[str]`, `Optional`, `TypedDict`; run `mypy` on your code
- [ ] Use the `logging` module instead of `print`
- [ ] Refactor `weather.py` into a `WeatherClient` class with type hints and clear errors

### Week 3: Async and the project
- [ ] `async`/`await`, `asyncio.gather`, `httpx.AsyncClient`
- [ ] Environment variables with `python-dotenv` (needed later for API keys)
- [ ] Basic tests with `pytest`
- [ ] **Project:** fetch data for 5+ cities concurrently, save to JSON or CSV, with tests and a README

---

## Weeks 4 to 5: FastAPI and databases

Goal: a REST API backed by PostgreSQL. Your Laravel and ASP.NET experience maps over directly.

### Week 4: FastAPI
- [ ] Routes, path and query params, request bodies with Pydantic models
- [ ] Response models, status codes, `HTTPException`, dependency injection
- [ ] Explore the auto-generated docs at `/docs`

### Week 5: PostgreSQL and SQLAlchemy
- [ ] Run Postgres locally (`brew install postgresql@16` or Docker)
- [ ] SQLAlchemy 2.0 models and sessions; migrations with Alembic
- [ ] Endpoint tests with `pytest` and FastAPI's `TestClient`
- [ ] **Project:** a notes or task API with full CRUD, validation and tests

---

## Weeks 6 to 8: LLM fundamentals

Goal: call LLMs reliably from your own API.

### Week 6: LLM APIs and prompting
- [ ] Get an API key (Claude or OpenAI); store it in `.env`, never in Git
- [ ] Messages, system prompts, temperature, max tokens, streaming
- [ ] Prompting basics: clear instructions, examples, XML tags, step-by-step
- [ ] Track token usage and cost per call

### Week 7: Structured outputs
- [ ] Get JSON back and validate it with Pydantic
- [ ] Handle bad outputs: retries, fallbacks, timeouts, rate limits

### Week 8: Tool calling and the project
- [ ] Define tools, handle tool calls, return results to the model
- [ ] **Project:** FastAPI `/summarize` and `/classify` endpoints with structured output, error handling and tests

---

## Weeks 9 to 11: RAG (Portfolio project 1)

Goal: a chatbot that answers questions about uploaded PDFs, with citations.

### Week 9: Embeddings and chunking
- [ ] What embeddings are and how similarity search works
- [ ] Extract text from PDFs (`pypdf`); try chunk sizes and overlap
- [ ] Generate embeddings with an API

### Week 10: pgvector and retrieval
- [ ] Install the pgvector extension; store and query embeddings
- [ ] Build the pipeline: upload, chunk, embed, store, retrieve, answer
- [ ] Return the source page or chunk with each answer

### Week 11: Finish project 1
- [ ] Simple UI (Streamlit or a small React page)
- [ ] Test with 10+ questions and note where it fails
- [ ] README with architecture diagram, setup steps and screenshots

---

## Weeks 12 to 14: Agents, MCP and evals (Portfolio project 2)

Goal: a workflow agent that sorts support tickets and drafts replies, with measured quality.

### Week 12: Agents
- [ ] The agent loop: model, tools, observe, repeat; when to stop
- [ ] Build an agent with tools such as `classify_ticket`, `search_kb`, `draft_reply`
- [ ] Human approval before any reply is "sent"

### Week 13: MCP
- [ ] What MCP is: servers, tools, resources
- [ ] Build a small MCP server that exposes your ticket tools
- [ ] Connect it to Claude Desktop or Claude Code and test it

### Week 14: Evals and finish project 2
- [ ] Build a test set of 30+ sample tickets with expected categories
- [ ] Score accuracy, and grade reply quality with a rubric or LLM-as-judge
- [ ] Improve prompts and measure again; put the results in the README

---

## Weeks 15 to 16: Deploy and apply

Goal: both projects live, a polished GitHub, and applications going out.

### Week 15: Docker and deployment
- [ ] Write a `Dockerfile` and `docker-compose.yml` (app + Postgres)
- [ ] Deploy both projects (Render is simplest; AWS or Azure if you want cloud experience)
- [ ] Add a GitHub Actions workflow that runs tests on each push

### Week 16: Portfolio and applications
- [ ] Polish READMEs: problem, demo GIF, architecture, tech stack, how to run
- [ ] Record a 2 to 3 minute demo video for each project
- [ ] Pin the projects on GitHub; update your GitHub profile README
- [ ] Update your CV and LinkedIn with both projects and the AI skills
- [ ] Start applying: aim for 5 to 10 tailored applications a week

---

## Weekly checklist

- [ ] Hit 7 to 14 hours of focused study
- [ ] Pushed to GitHub at least once
- [ ] Can explain every line I committed
- [ ] Wrote a `LEARNING_LOG.md` entry
- [ ] Planned next week's tasks