"""
Main CLI Interface for AI Software House
"""

import os
import sys
from typing import Optional, Dict
from datetime import datetime
import click
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, Confirm
from rich.markdown import Markdown
from dotenv import load_dotenv

from .config import Config
from .crew import SoftwareHouseCrew
from .state_manager import get_state_manager
from .autonomous_crew import AutonomousSoftwareHouse

# Load environment variables
load_dotenv()

# Initialize console for rich output
console = Console()
state_manager = get_state_manager()


def display_welcome():
    """Display welcome message"""
    welcome_text = """
# 🏢 AI Software House

Welcome to your AI-powered software development team!

Your team consists of:
- 👔 **Product Manager**: Coordinates the team and manages projects
- 💻 **Mid-Level Developer**: Implements features and creates pull requests
- 🎯 **Senior Developer**: Reviews code and handles complex tasks
- 🧪 **QA Tester**: Tests features and ensures quality

Let's build something amazing together!
    """
    
    console.print(Panel(Markdown(welcome_text), border_style="blue"))


def display_config_status():
    """Display configuration status"""
    console.print("\n[bold]Configuration Status:[/bold]")
    
    status_items = []
    
    # Check API keys
    if Config.OPENAI_API_KEY:
        status_items.append("✓ OpenAI API Key configured")
    if Config.ANTHROPIC_API_KEY:
        status_items.append("✓ Anthropic API Key configured")
    if Config.GITHUB_TOKEN:
        status_items.append("✓ GitHub Token configured")
    if Config.GITHUB_OWNER:
        status_items.append(f"✓ GitHub Owner: {Config.GITHUB_OWNER}")
    
    # Display model configuration
    status_items.append(f"\n[bold cyan]Model Configuration:[/bold cyan]")
    status_items.append(f"  PM: {Config.PM_MODEL}")
    status_items.append(f"  Senior Dev: {Config.SENIOR_DEVELOPER_MODEL}")
    status_items.append(f"  Mid Dev: {Config.MID_DEVELOPER_MODEL}")
    status_items.append(f"  Tester: {Config.TESTER_MODEL}")
    
    for item in status_items:
        console.print(f"  {item}")
    
    console.print()


@click.group()
def cli():
    """AI Software House - Your AI-powered development team"""
    pass


@cli.command()
def start():
    """Start an interactive session with your PM"""
    display_welcome()
    display_config_status()
    
    try:
        # Validate configuration
        Config.validate_config()
    except ValueError as e:
        console.print(f"\n[bold red]Configuration Error:[/bold red]")
        console.print(str(e))
        console.print("\nPlease check your .env file and ensure all required variables are set.")
        console.print("See env.template for reference.")
        return
    
    console.print("[bold green]✓ Configuration validated successfully![/bold green]\n")
    
    # Initialize the crew
    console.print("[yellow]Initializing your development team...[/yellow]")
    crew = SoftwareHouseCrew()
    console.print("[bold green]✓ Team ready![/bold green]\n")
    
    # Check for existing project (just inform, don't interrupt)
    current_project = state_manager.load_current_project()
    if current_project:
        console.print("\n[yellow]💡 Tip: You have a project in progress![/yellow]")
        console.print(f"  Project: [cyan]{current_project.get('name', 'Unknown')}[/cyan]")
        console.print(f"  Use option 7 to resume it anytime.\n")
    
    # Main interaction loop
    while True:
        console.print("\n" + "="*80)
        console.print("[bold cyan]What would you like to work on?[/bold cyan]")
        console.print("="*80 + "\n")
        
        console.print("Options:")
        console.print("  1. Start a new project")
        console.print("  2. Implement a feature")
        console.print("  3. Review a pull request")
        console.print("  4. Test a feature")
        console.print("  5. Check project status")
        console.print("  6. View project history")
        console.print("  7. Resume previous project")
        console.print("  8. 🚀 Start Autonomous Mode (agents work automatically)")
        console.print("  9. Exit")
        
        choice = Prompt.ask("\nYour choice", choices=["1", "2", "3", "4", "5", "6", "7", "8", "9"])
        
        if choice == "1":
            handle_new_project(crew)
        elif choice == "2":
            handle_feature_implementation(crew)
        elif choice == "3":
            handle_code_review(crew)
        elif choice == "4":
            handle_testing(crew)
        elif choice == "5":
            handle_status_check(crew)
        elif choice == "6":
            handle_project_history()
        elif choice == "7":
            handle_resume_previous(crew)
        elif choice == "8":
            handle_autonomous_mode()
        elif choice == "9":
            console.print("\n[bold]Thank you for working with your AI team! 👋[/bold]\n")
            break


def handle_new_project(crew: SoftwareHouseCrew):
    """Handle new project creation"""
    console.print("\n[bold]📋 New Project Planning[/bold]\n")
    
    console.print("Please describe your project requirements.")
    console.print("Be as detailed as possible. Include:")
    console.print("  - What the project should do")
    console.print("  - Key features needed")
    console.print("  - Any technical requirements")
    console.print("  - Target users/audience")
    console.print("\nType 'END' on a new line when finished.\n")
    
    requirements_lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        requirements_lines.append(line)
    
    requirements = "\n".join(requirements_lines)
    
    if not requirements.strip():
        console.print("[red]No requirements provided. Cancelled.[/red]")
        return
    
    console.print(f"\n[yellow]Your PM is analyzing the requirements...[/yellow]\n")
    
    try:
        result = crew.run_initial_planning(requirements)
        
        console.print("\n" + "="*80)
        console.print("[bold green]✓ Project Planning Complete![/bold green]")
        console.print("="*80 + "\n")
        console.print(result)
        
        # Save project state
        project_name = Prompt.ask("\nWhat should we call this project?", default="My Project")
        repo_name = Prompt.ask("Repository name?", default=project_name.lower().replace(" ", "-"))
        
        state_manager.save_current_project({
            "name": project_name,
            "repo_name": repo_name,
            "status": "planning",
            "requirements": requirements,
            "plan": str(result)[:500],  # Save first 500 chars of plan
            "recent_activity": ["Project created"]
        })
        
        console.print(f"\n[green]✓ Project saved![/green]")
        console.print("\n[cyan]Next steps:[/cyan]")
        console.print("  - Use option 2 to implement features")
        console.print("  - Use option 5 to check project status")
        console.print("  - Use option 7 to resume this project later")
            
    except Exception as e:
        console.print(f"\n[bold red]Error:[/bold red] {str(e)}")
        console.print("\nPlease check your configuration and try again.")


def handle_feature_implementation(crew: SoftwareHouseCrew):
    """Handle feature implementation"""
    console.print("\n[bold]💻 Feature Implementation[/bold]\n")
    
    repo_name = Prompt.ask("Repository name")
    
    console.print("\nDescribe the feature to implement:")
    console.print("Type 'END' on a new line when finished.\n")
    
    feature_lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        feature_lines.append(line)
    
    feature_description = "\n".join(feature_lines)
    
    if not feature_description.strip():
        console.print("[red]No feature description provided. Cancelled.[/red]")
        return
    
    console.print("\nDefine acceptance criteria:")
    console.print("Type 'END' on a new line when finished.\n")
    
    criteria_lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        criteria_lines.append(line)
    
    acceptance_criteria = "\n".join(criteria_lines)
    
    task_card_url = Prompt.ask("Task card URL (optional, press Enter to skip)", default="")
    
    console.print(f"\n[yellow]Your Mid-Level Developer is working on this feature...[/yellow]\n")
    
    try:
        result = crew.run_feature_workflow(
            feature_description=feature_description,
            repo_name=repo_name,
            acceptance_criteria=acceptance_criteria,
            task_card_url=task_card_url if task_card_url else None
        )
        
        console.print("\n[bold green]✓ Feature implementation workflow completed![/bold green]\n")
        console.print("[cyan]Next step:[/cyan] Use option 3 to review the pull request")
            
    except Exception as e:
        console.print(f"\n[bold red]Error:[/bold red] {str(e)}")


def handle_code_review(crew: SoftwareHouseCrew):
    """Handle code review"""
    console.print("\n[bold]🎯 Code Review[/bold]\n")
    
    repo_name = Prompt.ask("Repository name")
    pr_number = Prompt.ask("Pull request number", default="1")
    pr_url = f"https://github.com/{Config.GITHUB_OWNER}/{repo_name}/pull/{pr_number}"
    
    console.print(f"\n[yellow]Your Senior Developer is reviewing the pull request...[/yellow]\n")
    
    try:
        result = crew.run_review_workflow(
            pr_url=pr_url,
            repo_name=repo_name,
            pr_number=int(pr_number)
        )
        
        console.print("\n[bold green]✓ Code review completed![/bold green]\n")
        console.print("[cyan]Next steps:[/cyan]")
        console.print("  - If approved: Use option 4 to test the feature")
        console.print("  - If changes needed: Developer will see review and can fix issues")
        console.print("  - Check the PR on GitHub for detailed feedback")
            
    except Exception as e:
        console.print(f"\n[bold red]Error:[/bold red] {str(e)}")


def handle_testing(crew: SoftwareHouseCrew):
    """Handle feature testing"""
    console.print("\n[bold]🧪 Feature Testing[/bold]\n")
    
    repo_name = Prompt.ask("Repository name")
    branch_name = Prompt.ask("Branch name to test")
    pr_number = Prompt.ask("Pull request number", default="1")
    pr_url = f"https://github.com/{Config.GITHUB_OWNER}/{repo_name}/pull/{pr_number}"
    
    console.print("\nFeature description:")
    console.print("Type 'END' on a new line when finished.\n")
    
    feature_lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        feature_lines.append(line)
    
    feature_description = "\n".join(feature_lines)
    
    console.print("\nAcceptance criteria:")
    console.print("Type 'END' on a new line when finished.\n")
    
    criteria_lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        criteria_lines.append(line)
    
    acceptance_criteria = "\n".join(criteria_lines)
    
    console.print(f"\n[yellow]Your QA Tester is testing the feature...[/yellow]\n")
    
    try:
        result = crew.run_testing_workflow(
            pr_url=pr_url,
            repo_name=repo_name,
            branch_name=branch_name,
            feature_description=feature_description,
            acceptance_criteria=acceptance_criteria
        )
        
        console.print("\n[bold green]✓ Testing completed![/bold green]\n")
        
    except Exception as e:
        console.print(f"\n[bold red]Error:[/bold red] {str(e)}")


def handle_status_check(crew: SoftwareHouseCrew):
    """Handle project status check"""
    console.print("\n[bold]📊 Project Status[/bold]\n")
    
    current_project = state_manager.load_current_project()
    if current_project:
        console.print(f"[cyan]Project:[/cyan] {current_project.get('name', 'Unknown')}")
        console.print(f"[cyan]Repository:[/cyan] {current_project.get('repo_name', 'Unknown')}")
        console.print(f"[cyan]Last Updated:[/cyan] {current_project.get('last_updated', 'Unknown')}")
        console.print(f"[cyan]Status:[/cyan] {current_project.get('status', 'In Progress')}")
        
        if 'github_url' in current_project:
            console.print(f"\n[cyan]GitHub:[/cyan] {current_project['github_url']}")
    else:
        console.print("[yellow]No active project found.[/yellow]")
    
    console.print(f"\nFor more details, check your GitHub: https://github.com/{Config.GITHUB_OWNER}")


def handle_project_history():
    """Display project history"""
    console.print("\n[bold]📚 Project History[/bold]\n")
    
    projects = state_manager.get_project_history()
    
    if not projects:
        console.print("[yellow]No project history found.[/yellow]")
        return
    
    console.print(f"Found {len(projects)} project(s):\n")
    
    for i, project in enumerate(projects[-10:], 1):  # Show last 10
        console.print(f"{i}. [cyan]{project.get('name', 'Unknown')}[/cyan]")
        console.print(f"   Repository: {project.get('repo_name', 'N/A')}")
        console.print(f"   Last Updated: {project.get('last_updated', 'N/A')}")
        console.print(f"   Status: {project.get('status', 'Unknown')}")
        console.print()


def handle_resume_previous(crew: SoftwareHouseCrew):
    """Handle resuming a previous project"""
    console.print("\n[bold]🔄 Resume Previous Project[/bold]\n")
    
    current_project = state_manager.load_current_project()
    
    if not current_project:
        console.print("[yellow]No project to resume. Start a new project first![/yellow]")
        return
    
    handle_resume_project(crew, current_project)


def handle_resume_project(crew: SoftwareHouseCrew, project: Dict):
    """Resume working on an existing project"""
    console.print(f"\n[bold green]📋 Resuming: {project.get('name', 'Unknown')}[/bold green]\n")
    
    console.print(f"Repository: [cyan]{project.get('repo_name', 'Unknown')}[/cyan]")
    console.print(f"Last updated: {project.get('last_updated', 'Unknown')}")
    
    console.print("\nWhat would you like the PM to do?")
    console.print("Type your instructions, then 'END' on a new line.\n")
    console.print("Suggestions:")
    console.print(f"  - Continue with the next task")
    console.print(f"  - Check status of repository {project.get('repo_name')}")
    console.print(f"  - Review open pull requests")
    console.print(f"  - Plan the next feature")
    console.print()
    
    instruction_lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        instruction_lines.append(line)
    
    instructions = "\n".join(instruction_lines)
    
    if not instructions.strip():
        console.print("[red]No instructions provided. Cancelled.[/red]")
        return
    
    # Add context about the previous project
    full_context = f"""
I'm resuming work on a project that was started previously.

Previous Project Details:
- Name: {project.get('name', 'Unknown')}
- Repository: {project.get('repo_name', 'Unknown')}
- Last Updated: {project.get('last_updated', 'Unknown')}

Please check the GitHub repository for the current state, existing issues, and pull requests.

User Instructions:
{instructions}
"""
    
    console.print(f"\n[yellow]Your PM is analyzing the project state...[/yellow]\n")
    
    try:
        result = crew.run_initial_planning(full_context)
        
        console.print("\n" + "="*80)
        console.print("[bold green]✓ PM Response[/bold green]")
        console.print("="*80 + "\n")
        console.print(result)
        
        # Update project state
        project['last_updated'] = datetime.now().isoformat()
        project['recent_activity'] = project.get('recent_activity', [])
        project['recent_activity'].append(f"Resumed project - {instructions[:50]}...")
        state_manager.save_current_project(project)
        
    except Exception as e:
        console.print(f"\n[bold red]Error:[/bold red] {str(e)}")


def handle_autonomous_mode():
    """Start autonomous mode where agents work automatically"""
    console.print("\n[bold]🚀 Autonomous Mode[/bold]\n")

    current_project = state_manager.load_current_project()

    if not current_project:
        console.print("[red]No active project found. Please start a project first (option 1).[/red]")
        return

    project_name = current_project.get('name', 'Unknown')
    repo_name = current_project.get('repo_name', 'Unknown')

    console.print(f"Project: [cyan]{project_name}[/cyan]")
    console.print(f"Repository: [cyan]{repo_name}[/cyan]\n")

    console.print("[yellow]In autonomous mode, your AI team will:[/yellow]")
    console.print("  ✓ Load all open issues from GitHub")
    console.print("  ✓ Prioritize and assign tasks automatically")
    console.print("  ✓ Work on multiple tasks in parallel (2 developers)")
    console.print("  ✓ Auto-review code (senior developer)")
    console.print("  ✓ Auto-test features (QA tester)")
    console.print("  ✓ Auto-merge when approved and tested")
    console.print("  ✓ Auto-save state every minute")
    console.print("  ✓ Continue until all tasks are done\n")

    console.print("[cyan]🛡️ Safe Shutdown:[/cyan]")
    console.print("  - Press [bold]Ctrl+C[/bold] to stop gracefully")
    console.print("  - State is auto-saved every minute")
    console.print("  - Progress is preserved across restarts")
    console.print("  - Active tasks will complete before shutdown\n")

    if not Confirm.ask("Start autonomous mode?"):
        return

    try:
        # Start autonomous software house
        auto_house = AutonomousSoftwareHouse(project_name, repo_name)

        console.print("\n[dim]Starting workers...[/dim]")
        auto_house.start()

    except KeyboardInterrupt:
        console.print("\n\n[yellow]⚠ Graceful shutdown initiated...[/yellow]")
        if 'auto_house' in locals():
            auto_house.stop()
        console.print("[green]✓ Stopped safely - you can resume anytime[/green]")
    except Exception as e:
        console.print(f"\n[bold red]Error in autonomous mode:[/bold red] {str(e)}")
        # Try to save state even on error
        if 'auto_house' in locals():
            try:
                auto_house._save_state()
                console.print("[yellow]State saved before exit[/yellow]")
            except:
                pass


@cli.command()
@click.option('--requirements', '-r', help='Project requirements')
def plan(requirements: Optional[str]):
    """Create a project plan from requirements"""
    if not requirements:
        console.print("[red]Please provide requirements using --requirements[/red]")
        return
    
    try:
        Config.validate_config()
        crew = SoftwareHouseCrew()
        
        console.print(f"\n[yellow]Planning project...[/yellow]\n")
        result = crew.run_initial_planning(requirements)
        
        console.print("\n" + "="*80)
        console.print("[bold green]✓ Project Plan:[/bold green]")
        console.print("="*80 + "\n")
        console.print(result)
        
    except Exception as e:
        console.print(f"\n[bold red]Error:[/bold red] {str(e)}")


@cli.command()
@click.option('--repo', '-r', required=True, help='Repository name')
@click.option('--description', '-d', required=True, help='Feature description')
def implement(repo: str, description: str):
    """Implement a feature"""
    try:
        Config.validate_config()
        crew = SoftwareHouseCrew()
        
        console.print(f"\n[yellow]Implementing feature in {repo}...[/yellow]\n")
        result = crew.run_feature_workflow(
            feature_description=description,
            repo_name=repo,
            acceptance_criteria="As specified in task card"
        )
        
        console.print("\n[bold green]✓ Implementation completed![/bold green]\n")
        
    except Exception as e:
        console.print(f"\n[bold red]Error:[/bold red] {str(e)}")


@cli.command()
def config():
    """Show current configuration"""
    display_config_status()


if __name__ == "__main__":
    cli()

