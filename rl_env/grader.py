def grade(task: dict, choice: str) -> float:
    """
    Deterministic grader.
    Returns 1.0 for correct answer, 0.0 otherwise.
    Penalizes invalid choices with -0.1.
    """
    valid_choices = {"a", "b", "c"}
    if choice not in valid_choices:
        return -0.1  # penalize invalid/destructive actions
    if choice == task["correct"]:
        return 1.0
    return 0.0
