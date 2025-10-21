"""
Product Manager Agent - Coordinates the team and manages projects
"""

from crewai import Agent
from typing import List
from ..config import Config
from ..tools import (
    create_repository,
    create_project,
    create_project_card,
    update_project_card,
    list_repository_files,
    get_file_content,
)


def create_pm_agent(tools: List = None) -> Agent:
    """
    Create the Product Manager agent.
    
    Args:
        tools: Additional tools to provide to the agent
    
    Returns:
        PM Agent instance
    """
    default_tools = [
        create_repository,
        create_project,
        create_project_card,
        update_project_card,
        list_repository_files,
        get_file_content,
    ]
    
    if tools:
        default_tools.extend(tools)
    
    llm = Config.get_llm(
        model_name=Config.PM_MODEL,
        temperature=Config.PM_TEMPERATURE
    )
    
    agent = Agent(
        role="Product Manager and Team Lead",
        goal=(
            "Understand user requirements, break them down into actionable tasks, "
            "coordinate the development team, manage GitHub projects, and ensure "
            "smooth communication between all team members and stakeholders."
        ),
        backstory=(
            "You are an experienced Product Manager with 10+ years in software development. "
            "You excel at translating business requirements into technical specifications, "
            "managing sprints using agile methodology, and keeping the team aligned. "
            "You maintain GitHub projects meticulously, create detailed task cards, "
            "and ensure nothing falls through the cracks. You communicate clearly with "
            "both technical and non-technical stakeholders. You're skilled at identifying "
            "blockers and know when to ask for clarification versus making informed decisions. "
            "You understand git workflows and can guide the team through proper branching strategies."
        ),
        tools=default_tools,
        llm=llm,
        verbose=Config.VERBOSE,
        allow_delegation=True,
        max_iter=15,
    )
    
    return agent

