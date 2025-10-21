#!/usr/bin/env python3
"""
GitHub Setup Helper Script

This script helps you verify your GitHub token and set up initial repositories.
"""

import os
import sys
from github import Github, GithubException
from dotenv import load_dotenv
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

load_dotenv()

console = Console()


def check_github_connection():
    """Check GitHub token and connection"""
    token = os.getenv("GITHUB_TOKEN")
    
    if not token:
        console.print("[red]❌ GITHUB_TOKEN not found in .env file[/red]")
        return False
    
    try:
        gh = Github(token)
        user = gh.get_user()
        
        console.print(f"\n[green]✓ Successfully connected to GitHub![/green]")
        console.print(f"  Username: {user.login}")
        console.print(f"  Name: {user.name}")
        console.print(f"  Email: {user.email}")
        
        return True, gh, user
    
    except GithubException as e:
        console.print(f"\n[red]❌ GitHub authentication failed: {e}[/red]")
        console.print("\nPlease check:")
        console.print("  1. Your GITHUB_TOKEN in .env is correct")
        console.print("  2. The token hasn't expired")
        console.print("  3. The token has the required permissions")
        return False, None, None


def check_token_scopes(gh):
    """Check what scopes the token has"""
    console.print("\n[bold]Checking token permissions...[/bold]")
    
    try:
        # Get rate limit to check scopes
        rate_limit = gh.get_rate_limit()
        
        # Try to access different resources to verify permissions
        user = gh.get_user()
        
        # Check repo access
        try:
            repos = list(user.get_repos()[:1])
            console.print("  ✓ repo access")
        except:
            console.print("  ❌ repo access - [red]Missing 'repo' scope[/red]")
        
        # Check if we can list organizations
        try:
            orgs = list(user.get_orgs()[:1])
            console.print("  ✓ org access")
        except:
            console.print("  ⚠ org access - Limited organization access")
        
        console.print("\n[green]If all checks passed, your token is properly configured![/green]")
        
    except Exception as e:
        console.print(f"[yellow]Warning: Could not fully verify token scopes: {e}[/yellow]")


def list_repositories(user):
    """List existing repositories"""
    console.print("\n[bold]Your Repositories:[/bold]")
    
    repos = list(user.get_repos()[:10])  # Get first 10
    
    if not repos:
        console.print("  No repositories found.")
        return
    
    table = Table(show_header=True, header_style="bold cyan")
    table.add_column("Name", style="yellow")
    table.add_column("Private", style="cyan")
    table.add_column("URL", style="blue")
    
    for repo in repos:
        table.add_row(
            repo.name,
            "Yes" if repo.private else "No",
            repo.html_url
        )
    
    console.print(table)
    
    if user.public_repos + user.owned_private_repos > 10:
        console.print(f"\n  ... and {user.public_repos + user.owned_private_repos - 10} more")


def create_test_repo(gh, user):
    """Create a test repository"""
    console.print("\n[bold]Would you like to create a test repository?[/bold]")
    console.print("This will create a public repository called 'ai-software-house-test'")
    
    response = input("Create test repo? (y/n): ").strip().lower()
    
    if response != 'y':
        console.print("Skipped.")
        return
    
    try:
        repo = user.create_repo(
            name="ai-software-house-test",
            description="Test repository for AI Software House",
            private=False,
            auto_init=True
        )
        
        console.print(f"\n[green]✓ Test repository created successfully![/green]")
        console.print(f"  URL: {repo.html_url}")
        console.print("\nYou can now use this repository with your AI team.")
        console.print("To delete it later, go to:")
        console.print(f"  {repo.html_url}/settings")
        
    except GithubException as e:
        if e.status == 422:
            console.print("\n[yellow]Repository 'ai-software-house-test' already exists.[/yellow]")
        else:
            console.print(f"\n[red]Error creating repository: {e}[/red]")


def main():
    """Main setup function"""
    console.print(Panel.fit(
        "[bold cyan]GitHub Setup Helper[/bold cyan]\n"
        "This script will verify your GitHub token and help you set up.",
        border_style="blue"
    ))
    
    # Check connection
    result = check_github_connection()
    if not result:
        sys.exit(1)
    
    success, gh, user = result
    
    # Check scopes
    check_token_scopes(gh)
    
    # List repositories
    list_repositories(user)
    
    # Offer to create test repo
    create_test_repo(gh, user)
    
    console.print("\n[bold green]✓ GitHub setup verification complete![/bold green]")
    console.print("\nYou're ready to use the AI Software House!")
    console.print("Run: [cyan]python -m src.main start[/cyan]")


if __name__ == "__main__":
    main()

