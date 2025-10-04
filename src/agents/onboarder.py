def create_onboarding_plan(employee_name, position):
    """
    Creates a generic onboarding plan for a new employee.

    Args:
        employee_name (str): The name of the new employee.
        position (str): The position of the new employee.

    Returns:
        str: A formatted onboarding plan.
    """
    plan = f"""
Onboarding Plan for: {employee_name}
Position: {position}

---

**Week 1: Introduction and Setup**
- Welcome breakfast with the team.
- HR orientation and paperwork.
- IT setup: computer, accounts, and software.
- Introduction to company culture and values.
- Meet with manager to discuss role and expectations.

**Week 2: Training and Initial Tasks**
- Begin role-specific training.
- Shadow a team member.
- Complete first small-scale task.
- Weekly check-in with manager.

**Week 3: Integration and Collaboration**
- Collaborate with team members on a project.
- Attend departmental meetings.
- Set initial performance goals with manager.

**Week 4: Review and Planning**
- Review of first month's progress.
- Plan for the next 60 days.
- Q&A session with manager.
"""
    return plan