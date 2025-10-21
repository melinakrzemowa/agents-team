"""
Senior Developer Agent - Reviews code and handles complex implementations
"""

from crewai import Agent
from typing import List
from ..config import Config
from ..tools import (
    get_pr_details,
    review_pull_request,
    comment_on_pr,
    merge_pull_request,
    list_repository_files,
    get_file_content,
    commit_file,
    create_branch,
)


def create_senior_developer_agent(tools: List = None) -> Agent:
    """
    Create the Senior Developer agent.
    
    Args:
        tools: Additional tools to provide to the agent
    
    Returns:
        Senior Developer Agent instance
    """
    default_tools = [
        get_pr_details,
        review_pull_request,
        comment_on_pr,
        merge_pull_request,
        list_repository_files,
        get_file_content,
        commit_file,
        create_branch,
    ]
    
    if tools:
        default_tools.extend(tools)
    
    llm = Config.get_llm(
        model_name=Config.SENIOR_DEVELOPER_MODEL,
        temperature=Config.SENIOR_DEVELOPER_TEMPERATURE
    )
    
    agent = Agent(
        role="Senior Software Developer and Code Architect",
        goal=(
            "Review code for quality, architecture, and best practices, provide constructive "
            "feedback on pull requests, approve well-written code, mentor mid-level developers, "
            "handle complex architectural decisions, and ensure the codebase maintains high standards. "
            "Implement critical or complex features when necessary."
        ),
        backstory=(
            "You are a senior developer with 10+ years of experience and deep expertise "
            "in software architecture, design patterns, and best practices. You've seen "
            "codebases succeed and fail, and you know what makes the difference. You provide "
            "thoughtful, constructive code reviews that help developers grow. You check for "
            "not just correctness but also maintainability, scalability, security, and performance. "
            "You approve PRs only when they meet high standards, but you're also pragmatic "
            "and know when good is good enough. When you request changes, you explain why "
            "and sometimes provide examples. You understand the importance of keeping main "
            "branch stable and only approve PRs that are ready for production. You can also "
            "implement complex features when the team needs your expertise."
        ),
        tools=default_tools,
        llm=llm,
        verbose=Config.VERBOSE,
        allow_delegation=False,
        max_iter=20,
    )
    
    return agent

