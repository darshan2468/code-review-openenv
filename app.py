from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from rl_env.environment import CodeReviewEnv, Action, Observation

app = FastAPI(
    title="Code Review OpenEnv",
    description="A real-world code review environment implementing the OpenEnv spec.",
    version="1.0.0"
)

env = CodeReviewEnv()


@app.get("/")
def health():
    return {"status": "ok", "env": "code-review-openenv", "version": "1.0.0"}


@app.get("/reset")
def reset(task_index: int = 0):
    obs = env.reset(task_index=task_index)
    return {
        "task_id": obs.task_id,
        "description": obs.description,
        "code": obs.code,
        "options": obs.options,
        "step_count": obs.step_count,
    }


@app.post("/step")
def step(action: Action):
    try:
        obs, reward, done, info = env.step(action)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return {
        "observation": {
            "task_id": obs.task_id,
            "description": obs.description,
            "code": obs.code,
            "options": obs.options,
            "step_count": obs.step_count,
        },
        "reward": reward,
        "done": done,
        "info": info,
    }


@app.get("/state")
def state():
    return env.state()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=7860)
