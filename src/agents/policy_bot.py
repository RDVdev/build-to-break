import os

def answer_policy_question(question, policy_file='data/policies.txt'):
    """
    Answers a policy question based on a given policy file.

    Args:
        question (str): The user's question.
        policy_file (str): The path to the policy file.

    Returns:
        str: The answer to the question, or a message if the answer is not found.
    """
    if not os.path.exists(policy_file):
        return "Policy file not found."

    with open(policy_file, 'r') as f:
        policies = f.read()

    # Simple keyword matching to find the relevant policy section
    question_keywords = question.lower().split()

    # Search for policy sections, which are marked with '**'
    policy_sections = policies.split('**')

    for keyword in question_keywords:
        for i, section in enumerate(policy_sections):
            if keyword in section.lower() and i % 2 == 1: # Section titles are at odd indices
                # Return the title and the content
                return f"**{section.strip()}**\n{policy_sections[i+1].strip()}"

    return "I'm sorry, I couldn't find an answer to your question in the policy document."