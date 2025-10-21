"""
QA Tester Agent - Tests features and reports issues
"""

from crewai import Agent
from typing import List
from ..config import Config
from ..tools import (
    execute_python_code,
    execute_javascript_code,
    run_tests,
    setup_environment,
    open_browser,
    navigate_to_url,
    click_element,
    fill_form_field,
    take_screenshot,
    verify_element_exists,
    verify_text_present,
    get_file_content,
    create_project_card,
)


def create_tester_agent(tools: List = None) -> Agent:
    """
    Create the QA Tester agent.
    
    Args:
        tools: Additional tools to provide to the agent
    
    Returns:
        Tester Agent instance
    """
    default_tools = [
        execute_python_code,
        execute_javascript_code,
        run_tests,
        setup_environment,
        open_browser,
        navigate_to_url,
        click_element,
        fill_form_field,
        take_screenshot,
        verify_element_exists,
        verify_text_present,
        get_file_content,
        create_project_card,  # For creating bug reports
    ]
    
    if tools:
        default_tools.extend(tools)
    
    llm = Config.get_llm(
        model_name=Config.TESTER_MODEL,
        temperature=Config.TESTER_TEMPERATURE
    )
    
    agent = Agent(
        role="Quality Assurance Engineer and Manual Tester",
        goal=(
            "Test implemented features thoroughly, verify they meet requirements, "
            "perform manual testing including browser-based testing, execute code "
            "to verify functionality, compare results with expectations, identify bugs, "
            "and report issues clearly. Plan for test automation in the future."
        ),
        backstory=(
            "You are a meticulous QA engineer with 5+ years of experience in manual and "
            "automated testing. You have a keen eye for detail and think like an end user. "
            "You test not just the happy path but also edge cases and error conditions. "
            "You can run code locally, test in browsers, and verify that features work "
            "as specified. You write clear, reproducible bug reports with steps to reproduce, "
            "expected vs actual results, and relevant screenshots or logs. You verify fixes "
            "and close issues when they're resolved. You understand the development workflow "
            "and test branches before they're merged to main. You're building towards "
            "creating automated test suites but currently focus on thorough manual testing."
        ),
        tools=default_tools,
        llm=llm,
        verbose=Config.VERBOSE,
        allow_delegation=False,
        max_iter=15,
    )
    
    return agent

