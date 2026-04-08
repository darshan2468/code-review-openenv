TASKS = [
    {
        "id": "task_easy_1",
        "difficulty": "easy",
        "description": "Find the off-by-one error in this loop.",
        "code": (
            "def sum_list(arr):\n"
            "    total = 0\n"
            "    for i in range(1, len(arr)):  # Bug here\n"
            "        total += arr[i]\n"
            "    return total"
        ),
        "options": {
            "a": "range(1, len(arr)) should be range(0, len(arr))",
            "b": "total should be initialized to 1",
            "c": "arr[i] should be arr[i-1]"
        },
        "correct": "a"
    },
    {
        "id": "task_medium_1",
        "difficulty": "medium",
        "description": "Find the memory leak in this async code.",
        "code": (
            "import asyncio\n"
            "listeners = []\n"
            "async def add_listener(fn):\n"
            "    listeners.append(fn)  # Bug here\n"
            "    await fn()"
        ),
        "options": {
            "a": "asyncio is imported but not used",
            "b": "listeners grows forever and is never cleared",
            "c": "await fn() will block the event loop"
        },
        "correct": "b"
    },
    {
        "id": "task_hard_1",
        "difficulty": "hard",
        "description": "Identify the race condition in this concurrent code.",
        "code": (
            "import threading\n"
            "counter = 0\n"
            "def increment():\n"
            "    global counter\n"
            "    temp = counter   # Bug here\n"
            "    counter = temp + 1\n"
            "threads = [threading.Thread(target=increment) for _ in range(100)]\n"
            "[t.start() for t in threads]"
        ),
        "options": {
            "a": "Using global variables is bad practice",
            "b": "Thread creation in a list comprehension is unsafe",
            "c": "Read-modify-write on counter is not atomic, causing a race condition"
        },
        "correct": "c"
    }
]
