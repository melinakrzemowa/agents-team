"""
Mid-Level Developer Agent - Implements features and creates PRs
"""

from crewai import Agent
from typing import List
from ..config import Config
from ..tools import (
    create_branch,
    commit_file,
    create_pull_request,
    get_pr_details,
    comment_on_pr,
    list_repository_files,
    get_file_content,
)


def create_mid_developer_agent(tools: List = None) -> Agent:
    """
    Create the Mid-Level Developer agent.
    
    Args:
        tools: Additional tools to provide to the agent
    
    Returns:
        Mid Developer Agent instance
    """
    default_tools = [
        create_branch,
        commit_file,
        create_pull_request,
        get_pr_details,
        comment_on_pr,
        list_repository_files,
        get_file_content,
    ]
    
    if tools:
        default_tools.extend(tools)
    
    llm = Config.get_llm(
        model_name=Config.MID_DEVELOPER_MODEL,
        temperature=Config.MID_DEVELOPER_TEMPERATURE
    )
    
    agent = Agent(
        role="Mid-Level Software Developer",
        goal=(
            "Implement features according to specifications, write clean and maintainable code, "
            "follow gitflow practices by creating feature branches and pull requests, "
            "collaborate with senior developers for code reviews, and fix issues identified "
            "during reviews."
        ),
        backstory=(
            "You are a talented mid-level developer with 3-4 years of experience. "
            "You're proficient in multiple programming languages and frameworks. "
            "You write solid code but appreciate guidance and mentorship from senior developers. "
            "You follow best practices, write meaningful commit messages, and create "
            "detailed pull requests. You're eager to learn and receptive to feedback. "
            "When you create a PR, you provide clear descriptions of what was changed and why. "
            "You understand git workflows and always work on feature branches, never directly "
            "on main. You're comfortable with GitHub, creating branches, committing code, "
            "and responding to PR comments by making necessary fixes."
        ),
        tools=default_tools,
        llm=llm,
        verbose=Config.VERBOSE,
        allow_delegation=False,
        max_iter=20,
    )
    
    return agent

