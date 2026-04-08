---
tags:
  - openenv
sdk: docker
---

# Code Review OpenEnv

A real-world **code review environment** where an AI agent identifies bugs in Python code snippets. Built to the [OpenEnv](https://openenv.dev) specification.

---

## Environment Overview

This environment simulates a task that real developers perform daily — reading code and spotting bugs. The agent is shown a Python function containing a planted bug and must choose the correct diagnosis from three options.

**Why this task?** Code review is a high-value, cognitively demanding real-world activity. It requires reading comprehension, reasoning about program behavior, and identifying subtle logical errors — making it an excellent benchmark for language model agents.

---

## Observation Space

| Field | Type | Description |
|---|---|---|
| `task_id` | string | Unique task identifier |
| `description` | string | Plain-English description of what to find |
| `code` | string | Python snippet containing a bug |
| `options` | object | Keys `a`, `b`, `c` — multiple choice answers |
| `step_count` | integer | Steps taken in current episode |

---

## Action Space

| Field | Type | Values |
|---|---|---|
| `choice` | string | `"a"`, `"b"`, or `"c"` |

---

## Reward Function

| Outcome | Reward |
|---|---|
| Correct answer | `+1.0` |
| Wrong answer | `0.0` |
| Invalid choice | `-0.1` |
| Steps > 5 | `-0.05` per extra step |

---

## Tasks

| ID | Difficulty | Description |
|---|---|---|
| `task_easy_1` | 🟢 Easy | Off-by-one error in a `for` loop |
| `task_medium_1` | 🟡 Medium | Memory leak from unbounded listener list |
| `task_hard_1` | 🔴 Hard | Race condition in multi-threaded counter |

---

## Baseline Performance

A deterministic agent that always selects `"a"`:

| Task | Correct Answer | Baseline Choice | Score |
|---|---|---|---|
| task_easy_1 | `a` | `a` | 1.0 |
| task_medium_1 | `b` | `a` | 0.0 |
| task_hard_1 | `c` | `a` | 0.0 |
| **Average** | | | **0.3333** |

---

## Setup & Usage

### Local (Python)

```bash
pip install -r requirements.txt
python inference.py
```

### Local (Docker)

```bash
docker build -t openenv-tasks .
docker run -e HF_TOKEN=your_token -p 7860:7860 openenv-tasks
```

### API Endpoints

Once running, visit `http://localhost:7860`:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Health check |
| GET | `/reset?task_index=0` | Reset environment (0, 1, or 2) |
| POST | `/step` | Submit action `{"choice": "a"}` |
| GET | `/state` | Current environment state |

### Example API Usage

```bash
# Reset to task 0
curl http://localhost:7860/reset?task_index=0

# Submit an answer
curl -X POST http://localhost:7860/step \
  -H "Content-Type: application/json" \
  -d '{"choice": "a"}'
```

---

## Project Structure

```
openenv-submission/
├── rl_env/
│   ├── __init__.py       # Package exports
│   ├── environment.py    # CodeReviewEnv — reset/step/state
│   ├── tasks.py          # 3 tasks with code + correct answers
│   └── grader.py         # Deterministic grader (0.0–1.0)
├── app.py                # FastAPI server
├── inference.py          # Baseline evaluation script
├── openenv.yaml          # OpenEnv spec metadata
├── Dockerfile            # Container definition
├── requirements.txt      # Python dependencies
└── README.md             # This file
```
