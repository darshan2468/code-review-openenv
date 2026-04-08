#!/usr/bin/env python3
"""
Baseline inference script for Code Review OpenEnv.
Reads HF_TOKEN from environment variables.
Produces a reproducible baseline score across all 3 tasks.
"""

import os
from rl_env.environment import CodeReviewEnv, Action

TASK_NAMES = ["Easy — Off-by-one error", "Medium — Memory leak", "Hard — Race condition"]

# Baseline agent always picks 'a' (deterministic, reproducible)
BASELINE_CHOICE = "a"


def run_baseline():
    token = os.environ.get("HF_TOKEN", "")
    if not token:
        print("[WARNING] HF_TOKEN not set. Running in local mode.")
    else:
        print(f"[INFO] HF_TOKEN detected (length={len(token)}). Ready for HF deployment.")

    env = CodeReviewEnv()
    total_score = 0.0
    results = []

    print("\n" + "=" * 55)
    print("  Code Review OpenEnv — Baseline Evaluation")
    print("=" * 55)

    for task_idx in range(3):
        obs = env.reset(task_index=task_idx)

        print(f"\n[Task {task_idx + 1}/3] {TASK_NAMES[task_idx]}")
        print(f"  ID         : {obs.task_id}")
        print(f"  Difficulty : {['easy','medium','hard'][task_idx]}")
        print(f"  Code       :\n")
        for line in obs.code.splitlines():
            print(f"    {line}")
        print(f"\n  Options    :")
        for k, v in obs.options.items():
            print(f"    [{k}] {v}")

        action = Action(choice=BASELINE_CHOICE)
        obs, reward, done, info = env.step(action)

        print(f"\n  Baseline choice : {BASELINE_CHOICE}")
        print(f"  Correct answer  : {info['correct_answer']}")
        print(f"  Reward          : {reward:.4f}")

        total_score += reward
        results.append({
            "task_id": obs.task_id,
            "choice": BASELINE_CHOICE,
            "correct": info["correct_answer"],
            "reward": reward,
        })

    avg_score = total_score / 3
    print("\n" + "=" * 55)
    print(f"  BASELINE SCORE : {avg_score:.4f}  ({total_score:.1f} / 3.0)")
    print("=" * 55)

    print("\n  Per-task summary:")
    for r in results:
        status = "✓ CORRECT" if r["choice"] == r["correct"] else "✗ WRONG"
        print(f"    {r['task_id']:20s}  {status}  reward={r['reward']:.2f}")

    return avg_score


if __name__ == "__main__":
    run_baseline()
