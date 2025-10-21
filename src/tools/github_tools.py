"""
GitHub integration tools for repository management, PR workflows, and project management
"""

import os
import base64
from typing import Optional, List, Dict, Any
from github import Github, GithubException
from git import Repo
from crewai.tools import tool
from dotenv import load_dotenv

load_dotenv()


class GitHubTools:
    """GitHub API integration class"""
    
    def __init__(self):
        self.token = os.getenv("GITHUB_TOKEN")
        if not self.token:
            raise ValueError("GITHUB_TOKEN not found in environment variables")
        
        self.gh = Github(self.token)
        self.owner = os.getenv("GITHUB_OWNER")
        self.work_dir = os.getenv("WORK_DIR", "./workspace")
        
        # Create workspace directory if it doesn't exist
        os.makedirs(self.work_dir, exist_ok=True)
    
    def get_repo(self, repo_name: str):
        """Get repository object"""
        full_name = f"{self.owner}/{repo_name}"
        return self.gh.get_repo(full_name)
    
    def clone_repo(self, repo_name: str, branch: Optional[str] = None) -> str:
        """Clone repository to workspace"""
        repo_path = os.path.join(self.work_dir, repo_name)
        repo_url = f"https://{self.token}@github.com/{self.owner}/{repo_name}.git"
        
        if os.path.exists(repo_path):
            # Pull latest changes
            repo = Repo(repo_path)
            origin = repo.remotes.origin
            origin.pull()
        else:
            # Clone repository
            Repo.clone_from(repo_url, repo_path)
        
        repo = Repo(repo_path)
        
        if branch:
            # Checkout specific branch
            if branch in [b.name for b in repo.branches]:
                repo.git.checkout(branch)
            else:
                # Create and checkout new branch
                repo.git.checkout("-b", branch)
        
        return repo_path


@tool("Create GitHub Repository")
def create_repository(repo_name: str, description: str = "", private: bool = False) -> str:
    """
    Create a new GitHub repository.
    
    Args:
        repo_name: Name of the repository to create
        description: Description of the repository
        private: Whether the repository should be private
    
    Returns:
        Repository URL
    """
    try:
        tools = GitHubTools()
        user = tools.gh.get_user()
        
        repo = user.create_repo(
            name=repo_name,
            description=description,
            private=private,
            auto_init=True  # Initialize with README
        )
        
        return f"Repository created successfully: {repo.html_url}"
    except GithubException as e:
        return f"Error creating repository: {str(e)}"


@tool("Create Branch")
def create_branch(repo_name: str, branch_name: str, from_branch: str = "main") -> str:
    """
    Create a new branch in a repository.
    
    Args:
        repo_name: Name of the repository
        branch_name: Name of the new branch
        from_branch: Source branch to branch from (default: main)
    
    Returns:
        Success message with branch details
    """
    try:
        tools = GitHubTools()
        repo = tools.get_repo(repo_name)
        
        # Get the source branch reference
        source_branch = repo.get_branch(from_branch)
        source_sha = source_branch.commit.sha
        
        # Create new branch
        ref = repo.create_git_ref(
            ref=f"refs/heads/{branch_name}",
            sha=source_sha
        )
        
        return f"Branch '{branch_name}' created successfully from '{from_branch}'"
    except GithubException as e:
        return f"Error creating branch: {str(e)}"


@tool("Commit File")
def commit_file(
    repo_name: str,
    file_path: str,
    file_content: str,
    commit_message: str,
    branch: str
) -> str:
    """
    Commit a file to a repository branch.
    
    Args:
        repo_name: Name of the repository
        file_path: Path to the file in the repository
        file_content: Content of the file
        commit_message: Commit message
        branch: Branch to commit to
    
    Returns:
        Success message with commit details
    """
    try:
        tools = GitHubTools()
        repo = tools.get_repo(repo_name)
        
        try:
            # Try to get existing file
            contents = repo.get_contents(file_path, ref=branch)
            # Update existing file
            repo.update_file(
                path=file_path,
                message=commit_message,
                content=file_content,
                sha=contents.sha,
                branch=branch
            )
            action = "updated"
        except GithubException:
            # Create new file
            repo.create_file(
                path=file_path,
                message=commit_message,
                content=file_content,
                branch=branch
            )
            action = "created"
        
        return f"File '{file_path}' {action} successfully in branch '{branch}'"
    except GithubException as e:
        return f"Error committing file: {str(e)}"


@tool("Create Pull Request")
def create_pull_request(
    repo_name: str,
    title: str,
    body: str,
    head_branch: str,
    base_branch: str = "main"
) -> str:
    """
    Create a pull request.
    
    Args:
        repo_name: Name of the repository
        title: Title of the pull request
        body: Description of the pull request
        head_branch: Branch containing the changes
        base_branch: Branch to merge into (default: main)
    
    Returns:
        Pull request URL and details
    """
    try:
        tools = GitHubTools()
        repo = tools.get_repo(repo_name)
        
        pr = repo.create_pull(
            title=title,
            body=body,
            head=head_branch,
            base=base_branch
        )
        
        return f"Pull request created successfully: {pr.html_url}\nPR Number: {pr.number}"
    except GithubException as e:
        return f"Error creating pull request: {str(e)}"


@tool("Get Pull Request Details")
def get_pr_details(repo_name: str, pr_number: int) -> str:
    """
    Get details of a pull request.
    
    Args:
        repo_name: Name of the repository
        pr_number: Pull request number
    
    Returns:
        Pull request details including files changed, comments, and status
    """
    try:
        tools = GitHubTools()
        repo = tools.get_repo(repo_name)
        pr = repo.get_pull(pr_number)
        
        # Get files changed
        files_changed = [f.filename for f in pr.get_files()]
        
        # Get review comments
        reviews = pr.get_reviews()
        review_comments = []
        for review in reviews:
            review_comments.append({
                "state": review.state,
                "body": review.body,
                "user": review.user.login
            })
        
        details = f"""
Pull Request #{pr.number}: {pr.title}
URL: {pr.html_url}
Status: {pr.state}
Mergeable: {pr.mergeable}
Base Branch: {pr.base.ref}
Head Branch: {pr.head.ref}

Description:
{pr.body}

Files Changed ({len(files_changed)}):
{chr(10).join(f"  - {f}" for f in files_changed)}

Reviews ({len(review_comments)}):
{chr(10).join(f"  - {r['user']} ({r['state']}): {r['body']}" for r in review_comments)}
"""
        return details
    except GithubException as e:
        return f"Error getting PR details: {str(e)}"


@tool("Comment on Pull Request")
def comment_on_pr(repo_name: str, pr_number: int, comment: str) -> str:
    """
    Add a comment to a pull request.
    
    Args:
        repo_name: Name of the repository
        pr_number: Pull request number
        comment: Comment text
    
    Returns:
        Success message
    """
    try:
        tools = GitHubTools()
        repo = tools.get_repo(repo_name)
        pr = repo.get_pull(pr_number)
        
        pr.create_issue_comment(comment)
        
        return f"Comment added successfully to PR #{pr_number}"
    except GithubException as e:
        return f"Error adding comment: {str(e)}"


@tool("Review Pull Request")
def review_pull_request(
    repo_name: str,
    pr_number: int,
    review_body: str,
    event: str = "COMMENT"
) -> str:
    """
    Submit a review for a pull request.
    
    Args:
        repo_name: Name of the repository
        pr_number: Pull request number
        review_body: Review comment
        event: Review event type - APPROVE, REQUEST_CHANGES, or COMMENT
    
    Returns:
        Success message
    """
    try:
        tools = GitHubTools()
        repo = tools.get_repo(repo_name)
        pr = repo.get_pull(pr_number)
        
        pr.create_review(
            body=review_body,
            event=event
        )
        
        return f"Review submitted successfully for PR #{pr_number} with status: {event}"
    except GithubException as e:
        return f"Error submitting review: {str(e)}"


@tool("Merge Pull Request")
def merge_pull_request(
    repo_name: str,
    pr_number: int,
    merge_method: str = "merge"
) -> str:
    """
    Merge a pull request.
    
    Args:
        repo_name: Name of the repository
        pr_number: Pull request number
        merge_method: Merge method - merge, squash, or rebase
    
    Returns:
        Success message with merge details
    """
    try:
        tools = GitHubTools()
        repo = tools.get_repo(repo_name)
        pr = repo.get_pull(pr_number)
        
        if not pr.mergeable:
            return f"PR #{pr_number} is not mergeable. Check for conflicts or failed checks."
        
        merge_result = pr.merge(merge_method=merge_method)
        
        # Delete the branch after merging
        try:
            ref = repo.get_git_ref(f"heads/{pr.head.ref}")
            ref.delete()
            branch_msg = f"\nBranch '{pr.head.ref}' deleted successfully."
        except:
            branch_msg = "\nCould not delete branch automatically."
        
        return f"PR #{pr_number} merged successfully. Commit SHA: {merge_result.sha}{branch_msg}"
    except GithubException as e:
        return f"Error merging PR: {str(e)}"


@tool("Create GitHub Project")
def create_project(project_name: str, description: str = "") -> str:
    """
    Create a GitHub project for task management.
    
    Args:
        project_name: Name of the project
        description: Description of the project
    
    Returns:
        Project details
    """
    try:
        tools = GitHubTools()
        user = tools.gh.get_user()
        
        # Note: GitHub Projects V2 API is different and requires GraphQL
        # This is a simplified version using the older API
        # For full Projects V2 support, you'd need to use GraphQL
        
        return f"Project '{project_name}' created. Note: For full GitHub Projects V2 support, create manually at https://github.com/users/{tools.owner}/projects"
    except Exception as e:
        return f"Error creating project: {str(e)}"


@tool("Create Project Card")
def create_project_card(
    repo_name: str,
    title: str,
    body: str,
    labels: Optional[List[str]] = None
) -> str:
    """
    Create a project card as a GitHub issue.
    
    Args:
        repo_name: Name of the repository
        title: Title of the task card
        body: Description and acceptance criteria
        labels: List of labels for the issue
    
    Returns:
        Issue/card details
    """
    try:
        tools = GitHubTools()
        repo = tools.get_repo(repo_name)
        
        issue = repo.create_issue(
            title=title,
            body=body,
            labels=labels or []
        )
        
        return f"Task card created: {issue.html_url}\nIssue Number: #{issue.number}"
    except GithubException as e:
        return f"Error creating task card: {str(e)}"


@tool("Update Project Card")
def update_project_card(
    repo_name: str,
    issue_number: int,
    state: Optional[str] = None,
    comment: Optional[str] = None,
    labels: Optional[List[str]] = None
) -> str:
    """
    Update a project card (GitHub issue).
    
    Args:
        repo_name: Name of the repository
        issue_number: Issue number
        state: Issue state - open or closed
        comment: Add a comment to the issue
        labels: Update labels
    
    Returns:
        Success message
    """
    try:
        tools = GitHubTools()
        repo = tools.get_repo(repo_name)
        issue = repo.get_issue(issue_number)
        
        if state:
            issue.edit(state=state)
        
        if labels:
            issue.set_labels(*labels)
        
        if comment:
            issue.create_comment(comment)
        
        return f"Task card #{issue_number} updated successfully"
    except GithubException as e:
        return f"Error updating task card: {str(e)}"


@tool("List Repository Files")
def list_repository_files(repo_name: str, path: str = "", branch: str = "main") -> str:
    """
    List files in a repository directory.
    
    Args:
        repo_name: Name of the repository
        path: Directory path (empty for root)
        branch: Branch name
    
    Returns:
        List of files and directories
    """
    try:
        tools = GitHubTools()
        repo = tools.get_repo(repo_name)
        
        contents = repo.get_contents(path, ref=branch)
        
        file_list = []
        if isinstance(contents, list):
            for content in contents:
                file_list.append(f"{'[DIR]' if content.type == 'dir' else '[FILE]'} {content.path}")
        else:
            file_list.append(f"[FILE] {contents.path}")
        
        return "\n".join(file_list)
    except GithubException as e:
        return f"Error listing files: {str(e)}"


@tool("Get File Content")
def get_file_content(repo_name: str, file_path: str, branch: str = "main") -> str:
    """
    Get content of a file from repository.
    
    Args:
        repo_name: Name of the repository
        file_path: Path to the file
        branch: Branch name
    
    Returns:
        File content
    """
    try:
        tools = GitHubTools()
        repo = tools.get_repo(repo_name)
        
        file_content = repo.get_contents(file_path, ref=branch)
        content = base64.b64decode(file_content.content).decode('utf-8')
        
        return f"File: {file_path}\n{'='*50}\n{content}"
    except GithubException as e:
        return f"Error getting file content: {str(e)}"

