from pydantic import BaseModel
from typing import Optional, Tuple, Any, Dict
from rl_env.tasks import TASKS
from rl_env import grader as grader_module


class Observation(BaseModel):
    task_id: str
    description: str
    code: str
    options: Dict[str, str]
    step_count: int = 0


class Action(BaseModel):
    choice: str  # must be "a", "b", or "c"


class Reward(BaseModel):
    value: float
    reason: str


class CodeReviewEnv:
    def __init__(self):
        self.current_task = None
        self.done = False
        self.step_count = 0
        self._task_index = 0

    def reset(self, task_index: int = 0) -> Observation:
        self._task_index = task_index % len(TASKS)
        self.current_task = TASKS[self._task_index]
        self.done = False
        self.step_count = 0
        return self._make_observation()

    def step(self, action: Action) -> Tuple[Observation, float, bool, Dict[str, Any]]:
        if self.done:
            raise ValueError("Episode is done. Call reset() to start a new episode.")

        self.step_count += 1
        reward_value = grader_module.grade(self.current_task, action.choice)

        # Penalize if agent takes too many steps (shouldn't happen in 1-step env)
        if self.step_count > 5:
            reward_value -= 0.05 * (self.step_count - 5)

        self.done = True
        obs = self._make_observation()
        info = {
            "correct_answer": self.current_task["correct"],
            "your_choice": action.choice,
            "task_difficulty": self.current_task["difficulty"],
        }
        return obs, reward_value, self.done, info

    def state(self) -> Dict[str, Any]:
        return {
            "current_task_id": self.current_task["id"] if self.current_task else None,
            "difficulty": self.current_task["difficulty"] if self.current_task else None,
            "done": self.done,
            "step_count": self.step_count,
        }

    def _make_observation(self) -> Observation:
        return Observation(
            task_id=self.current_task["id"],
            description=self.current_task["description"],
            code=self.current_task["code"],
            options=self.current_task["options"],
            step_count=self.step_count,
        )
