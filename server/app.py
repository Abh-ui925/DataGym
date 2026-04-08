from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn

from env.environment import DataPipelineEnv
from graders import grade_task
from tasks.easy_task import EASY_TASKS
from tasks.medium_task import MEDIUM_TASKS
from tasks.hard_task import HARD_TASKS

app = FastAPI(
    title="DataGym",
    description="An OpenEnv Environment for Autonomous Data Cleaning & Pipeline Optimization",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

env = DataPipelineEnv()


class ActionRequest(BaseModel):
    action_type: str


@app.get("/")
def root():
    return {
        "name": "DataGym",
        "status": "running",
        "endpoints": ["/reset", "/step", "/eval", "/eval/all", "/docs"]
    }


@app.get("/reset")
def reset():
    state = env.reset()
    return {"status": "ok", "state": state}


@app.post("/step")
def step(action: ActionRequest):
    valid_actions = [
        "fill_missing_mean",
        "drop_missing",
        "remove_duplicates",
        "normalize",
        "remove_outliers",
        "drop_low_corr_features",
        "encode_categorical",
        "do_nothing"
    ]
    if action.action_type not in valid_actions:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid action '{action.action_type}'. Valid actions: {valid_actions}"
        )

    state, reward, done, info = env.step({"action_type": action.action_type})
    return {
        "state":  state,
        "reward": reward,
        "done":   done,
        "info":   info
    }


@app.get("/eval")
def eval_summary():
    all_tasks = EASY_TASKS + MEDIUM_TASKS + HARD_TASKS
    results = []
    passed = 0

    for task in all_tasks:
        r = grade_task(task)
        if r["passed"]:
            passed += 1
        results.append(r)

    return {
        "total":   len(all_tasks),
        "passed":  passed,
        "failed":  len(all_tasks) - passed,
        "results": results
    }


@app.get("/eval/{difficulty}")
def eval_by_difficulty(difficulty: str):
    mapping = {
        "easy":   EASY_TASKS,
        "medium": MEDIUM_TASKS,
        "hard":   HARD_TASKS
    }
    if difficulty not in mapping:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid difficulty '{difficulty}'. Choose from: easy, medium, hard"
        )

    tasks = mapping[difficulty]
    results = [grade_task(t) for t in tasks]
    passed = sum(1 for r in results if r["passed"])

    return {
        "difficulty": difficulty,
        "total":      len(tasks),
        "passed":     passed,
        "results":    results
    }


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=7860)