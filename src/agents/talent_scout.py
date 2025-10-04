import os

def screen_resume(resume_path, keywords):
    """
    Screens a resume for a given list of keywords.

    Args:
        resume_path (str): The path to the resume file.
        keywords (list): A list of keywords to search for.

    Returns:
        list: A list of keywords found in the resume.
    """
    if not os.path.exists(resume_path):
        return "Resume file not found."

    with open(resume_path, 'r') as f:
        resume_text = f.read().lower()

    found_keywords = [keyword for keyword in keywords if keyword.lower() in resume_text]
    return found_keywords