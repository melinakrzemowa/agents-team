"""
Error Handler - Centralized error handling and user notifications
"""

import traceback
from datetime import datetime
from typing import Dict, Any, Optional
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


class ErrorSeverity:
    """Error severity levels"""
    INFO = "info"
    WARNING = "warning"
    ERROR = "error"
    CRITICAL = "critical"


class ErrorHandler:
    """Centralized error handling and logging"""
    
    def __init__(self):
        self.errors = []
        self.warnings = []
        self.max_errors = 100
    
    def log_error(self, 
                  error: Exception, 
                  context: str,
                  severity: str = ErrorSeverity.ERROR,
                  agent: str = "system",
                  recoverable: bool = True) -> Dict[str, Any]:
        """
        Log an error with full context
        
        Args:
            error: The exception
            context: What was being done when error occurred
            severity: Error severity level
            agent: Which agent encountered the error
            recoverable: Whether the error can be recovered from
        
        Returns:
            Error info dict
        """
        error_info = {
            'timestamp': datetime.now().isoformat(),
            'agent': agent,
            'context': context,
            'error_type': type(error).__name__,
            'error_message': str(error),
            'severity': severity,
            'recoverable': recoverable,
            'traceback': traceback.format_exc() if severity == ErrorSeverity.CRITICAL else None
        }
        
        if severity in [ErrorSeverity.ERROR, ErrorSeverity.CRITICAL]:
            self.errors.append(error_info)
            self._display_error(error_info)
        else:
            self.warnings.append(error_info)
        
        # Keep only recent errors
        if len(self.errors) > self.max_errors:
            self.errors = self.errors[-self.max_errors:]
        
        return error_info
    
    def _display_error(self, error_info: Dict[str, Any]):
        """Display error to user in a visible way"""
        severity = error_info['severity']
        agent = error_info['agent']
        context = error_info['context']
        error_msg = error_info['error_message']
        
        # Choose color based on severity
        if severity == ErrorSeverity.CRITICAL:
            style = "bold red on white"
            icon = "🚨"
        else:
            style = "red"
            icon = "❌"
        
        # Create error panel
        error_text = f"""
{icon} **Error in {agent.upper()}**

**Context:** {context}

**Error:** {error_msg}

**Recoverable:** {"Yes - will retry" if error_info['recoverable'] else "No - manual intervention needed"}

**Time:** {error_info['timestamp']}
"""
        
        console.print()
        console.print(Panel(
            error_text,
            title=f"[{style}]ERROR[/{style}]",
            border_style=style,
            expand=False
        ))
        console.print()
    
    def handle_github_404(self, 
                         resource: str,
                         repo_name: str,
                         error: Exception,
                         agent: str) -> Dict[str, Any]:
        """
        Handle GitHub 404 errors specifically
        
        Args:
            resource: What was being accessed (PR, issue, repo, etc.)
            repo_name: Repository name
            error: The exception
            agent: Which agent encountered it
        
        Returns:
            Error info with suggestions
        """
        suggestions = []
        
        if "pull" in resource.lower():
            suggestions = [
                "PR may not exist yet",
                f"Check if PR was created in repository: {repo_name}",
                "Verify PR number is correct",
                "Repository might be wrong"
            ]
        elif "repo" in resource.lower():
            suggestions = [
                f"Repository '{repo_name}' may not exist",
                "Check GITHUB_OWNER in .env matches repository owner",
                "Verify GitHub token has access to this repository",
                "Repository might need to be created first"
            ]
        elif "issue" in resource.lower():
            suggestions = [
                "Issue may not exist",
                f"Check issues in repository: {repo_name}",
                "Verify issue number is correct"
            ]
        
        error_info = self.log_error(
            error=error,
            context=f"Accessing {resource} in {repo_name}",
            severity=ErrorSeverity.ERROR,
            agent=agent,
            recoverable=True
        )
        
        # Display suggestions
        if suggestions:
            console.print("[yellow]💡 Suggestions:[/yellow]")
            for suggestion in suggestions:
                console.print(f"  • {suggestion}")
            console.print()
        
        return error_info
    
    def handle_permission_error(self,
                               action: str,
                               resource: str,
                               error: Exception,
                               agent: str) -> Dict[str, Any]:
        """
        Handle permission/403 errors
        
        Args:
            action: What was being attempted
            resource: What resource
            error: The exception
            agent: Which agent
        
        Returns:
            Error info with fix instructions
        """
        error_info = self.log_error(
            error=error,
            context=f"{action} on {resource}",
            severity=ErrorSeverity.CRITICAL,
            agent=agent,
            recoverable=False
        )
        
        # Display fix instructions
        console.print("[bold red]🔒 Permission Error - Manual Fix Required[/bold red]\n")
        console.print("[yellow]Your GitHub token is missing required permissions.[/yellow]\n")
        console.print("[cyan]To fix:[/cyan]")
        console.print("  1. Go to: https://github.com/settings/tokens")
        console.print("  2. Create new token with these scopes:")
        console.print("     ☑️  repo (all)")
        console.print("     ☑️  workflow")
        console.print("     ☑️  write:packages")
        console.print("     ☑️  project")
        console.print("  3. Update GITHUB_TOKEN in .env")
        console.print("  4. Restart autonomous mode\n")
        console.print(f"See: FIX_GITHUB_TOKEN.md for detailed instructions\n")
        
        return error_info
    
    def get_error_summary(self) -> Table:
        """Get a summary table of recent errors"""
        table = Table(title="Recent Errors", show_header=True, header_style="bold red")
        table.add_column("Time", style="dim")
        table.add_column("Agent", style="cyan")
        table.add_column("Error", style="red")
        table.add_column("Recoverable", style="yellow")
        
        for error in self.errors[-10:]:  # Last 10 errors
            time_str = error['timestamp'].split('T')[1][:8]  # HH:MM:SS
            table.add_row(
                time_str,
                error['agent'],
                f"{error['error_type']}: {error['error_message'][:40]}...",
                "Yes" if error['recoverable'] else "No"
            )
        
        return table
    
    def has_critical_errors(self) -> bool:
        """Check if there are any critical errors"""
        return any(e['severity'] == ErrorSeverity.CRITICAL for e in self.errors)
    
    def suggest_recovery(self, error_info: Dict[str, Any]) -> Optional[str]:
        """Suggest recovery action for an error"""
        error_type = error_info['error_type']
        error_msg = error_info['error_message'].lower()
        
        if '404' in error_msg:
            if 'pull' in error_msg:
                return "skip_task"  # Skip to next task
            elif 'repository' in error_msg or 'repo' in error_msg:
                return "create_repository"  # Try to create repo
            else:
                return "skip_task"
        
        elif '403' in error_msg or 'permission' in error_msg:
            return "stop"  # Stop and require manual fix
        
        elif 'rate limit' in error_msg:
            return "wait"  # Wait and retry
        
        elif 'timeout' in error_msg or 'connection' in error_msg:
            return "retry"  # Retry operation
        
        else:
            return "retry"  # Default: retry once


# Global error handler instance
_error_handler = None


def get_error_handler() -> ErrorHandler:
    """Get or create global error handler"""
    global _error_handler
    if _error_handler is None:
        _error_handler = ErrorHandler()
    return _error_handler

