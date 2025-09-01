import time
from agents.planner import get_next_task
from agents.prompt_driver import query_codex, explain_task_to_user
from agents.verifier import validate_output
from agents.interface import user_confirm

def main():
    print("🚀 TaskPilot: Human-in-the-Loop Codex/Claude Agent Runner")
    while True:
        task = get_next_task()
        if not task:
            print("✅ All tasks completed.")
            break

        print(f"🔍 Next Task: {task['Parent Task']} - {task['Subtask']}")
        explanation = explain_task_to_user(task)
        print(f"🧠 Explanation:\n{explanation}")

        if not user_confirm("Proceed with prompt to Codex?"):
            print("⏩ Skipping task.")
            continue

        output = query_codex(task)

        if not validate_output(output):
            print("❌ Output failed verification.")
            continue

        print(f"✅ Output is ready:\n{output}")
        if user_confirm("Run or apply this code?"):
            exec(output)  # Caution: Replace with safer sandbox exec
        else:
            print("❌ Skipped execution.")

        time.sleep(1)

if __name__ == "__main__":
    main()