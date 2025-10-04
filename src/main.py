import json
import os
from datetime import datetime

from agents.talent_scout import screen_resume
from agents.onboarder import create_onboarding_plan
from agents.policy_bot import answer_policy_question

MEMORY_FILE = 'data/memory.json'

def load_memory():
    """Loads the memory from the JSON file."""
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, 'r') as f:
            return json.load(f)
    return []

def save_to_memory(agent, inputs, result):
    """Saves an interaction to the memory file."""
    memory = load_memory()

    interaction = {
        'timestamp': datetime.now().isoformat(),
        'agent': agent,
        'inputs': inputs,
        'result': result
    }

    memory.append(interaction)

    with open(MEMORY_FILE, 'w') as f:
        json.dump(memory, f, indent=4)

def main():
    """Main function for the multi-agent automation system."""
    print("Welcome to the Multi-Agent Automation System!")

    while True:
        print("\nSelect an agent:")
        print("1. TalentScout (Resume Screening)")
        print("2. Onboarder (Create Onboarding Plan)")
        print("3. PolicyBot (Answer Policy Questions)")
        print("4. Exit")

        try:
            choice = input("Enter your choice (1-4): ")
        except EOFError:
            print("\nExiting the system. Goodbye!")
            break

        if choice == '1':
            resume_path = input("Enter the path to the resume file (default: data/resume.txt): ") or "data/resume.txt"
            keywords_str = input("Enter keywords to search for (e.g., python,javascript): ")
            keywords = [k.strip() for k in keywords_str.split(',')]

            result = screen_resume(resume_path, keywords)
            print("\n--- TalentScout Result ---")
            if isinstance(result, list):
                if result:
                    print(f"Found keywords: {', '.join(result)}")
                else:
                    print("No matching keywords found.")
            else:
                print(result)
            print("--------------------------")

            save_to_memory('TalentScout', {'resume_path': resume_path, 'keywords': keywords}, result)

        elif choice == '2':
            employee_name = input("Enter the new employee's name: ")
            position = input("Enter the new employee's position: ")

            plan = create_onboarding_plan(employee_name, position)
            print("\n--- Onboarder Result ---")
            print(plan)
            print("------------------------")

            save_to_memory('Onboarder', {'employee_name': employee_name, 'position': position}, plan)

        elif choice == '3':
            question = input("What is your policy question? ")

            answer = answer_policy_question(question)
            print("\n--- PolicyBot Result ---")
            print(answer)
            print("------------------------")

            save_to_memory('PolicyBot', {'question': question}, answer)

        elif choice == '4':
            print("Exiting the system. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 4.")

if __name__ == "__main__":
    main()