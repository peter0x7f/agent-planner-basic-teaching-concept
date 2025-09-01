def user_confirm(question):
    ans = input(f"{question} (y/n): ").lower()
    return ans.strip() == 'y'