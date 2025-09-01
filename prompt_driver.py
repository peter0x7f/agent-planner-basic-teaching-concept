def explain_task_to_user(task):
    return f"To complete this task: {task['Subtask']}, we need to design and validate the necessary logic."

def query_codex(task):
    prompt = f"Write Python code to: {task['Subtask']}"
    return f"# Code for: {task['Subtask']}\nprint('Executing: {task['Subtask']}')"