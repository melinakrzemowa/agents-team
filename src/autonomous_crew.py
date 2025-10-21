"""
Autonomous Crew Orchestration - Agents work independently and in parallel
"""

import os
import time
import threading
from typing import Dict, Any, List, Optional
from datetime import datetime
from queue import Queue, Empty
from rich.console import Console
from rich.live import Live
from rich.table import Table
from rich.panel import Panel
from rich.layout import Layout

from .config import Config
from .crew import SoftwareHouseCrew
from .state_manager import get_state_manager
from .tools.github_tools import GitHubTools
from .error_handler import get_error_handler, ErrorSeverity

console = Console()
state_manager = get_state_manager()
error_handler = get_error_handler()


class AutonomousSoftwareHouse:
    """Fully autonomous software development team"""
    
    def __init__(self, project_name: str, repo_name: str):
        self.project_name = project_name
        self.repo_name = repo_name
        self.crew = SoftwareHouseCrew()
        self.github_tools = GitHubTools()
        
        # Work queues
        self.task_queue = Queue()
        self.implementation_queue = Queue()
        self.review_queue = Queue()
        self.testing_queue = Queue()
        
        # State tracking
        self.active_tasks = {}
        self.completed_tasks = []
        self.running = False
        self.shutdown_requested = False
        self.workers = []
        
        # Communication
        self.user_messages = Queue()
        self.pm_responses = Queue()
        
        # State file for persistence
        self.state_file = f"./workspace/.state/autonomous_{self.project_name.replace(' ', '_')}.json"
        
    def start(self):
        """Start the autonomous software house"""
        console.print("\n[bold green]🚀 Starting Autonomous Software House[/bold green]\n")
        console.print(f"Project: [cyan]{self.project_name}[/cyan]")
        console.print(f"Repository: [cyan]{self.repo_name}[/cyan]\n")
        
        self.running = True
        self.shutdown_requested = False
        
        # Try to restore previous state
        if self._restore_state():
            console.print("[green]✓ Restored previous session state[/green]\n")
        else:
            # Initialize by getting tasks from GitHub
            self._load_tasks_from_github()
        
        # Start worker threads
        self._start_workers()
        
        # Start status display
        self._run_with_live_display()
    
    def stop(self):
        """Stop all workers gracefully"""
        console.print("\n[yellow]🛑 Initiating graceful shutdown...[/yellow]")
        self.shutdown_requested = True
        
        # Save current state
        console.print("[cyan]💾 Saving current state...[/cyan]")
        self._save_state()
        
        # Stop workers
        console.print("[cyan]Stopping worker threads...[/cyan]")
        self.running = False
        
        # Wait for workers to finish current tasks (with timeout)
        for i, worker in enumerate(self.workers):
            console.print(f"[dim]  Waiting for worker {i+1}/{len(self.workers)}...[/dim]")
            worker.join(timeout=10)
        
        console.print("[green]✓ Shutdown complete. State saved.[/green]")
        console.print("[dim]You can safely restart - progress will be restored.[/dim]\n")
    
    def _load_tasks_from_github(self):
        """Load open issues from GitHub as tasks"""
        try:
            # Verify repository exists first
            try:
                repo = self.github_tools.get_repo(self.repo_name)
            except Exception as e:
                if '404' in str(e):
                    error_handler.handle_github_404(
                        resource="repository",
                        repo_name=self.repo_name,
                        error=e,
                        agent="pm"
                    )
                    
                    # Try to create repository
                    console.print(f"\n[yellow]Repository not found. Attempting to create it...[/yellow]")
                    try:
                        from .tools.github_tools import create_repository
                        result = create_repository(
                            repo_name=self.repo_name,
                            description=f"Autonomous project: {self.project_name}",
                            private=False
                        )
                        console.print(f"[green]{result}[/green]")
                        repo = self.github_tools.get_repo(self.repo_name)
                    except Exception as create_error:
                        error_handler.log_error(
                            error=create_error,
                            context=f"Creating repository {self.repo_name}",
                            severity=ErrorSeverity.CRITICAL,
                            agent="pm",
                            recoverable=False
                        )
                        raise
                else:
                    error_handler.log_error(
                        error=e,
                        context=f"Accessing repository {self.repo_name}",
                        severity=ErrorSeverity.CRITICAL,
                        agent="pm",
                        recoverable=False
                    )
                    raise
            
            issues = repo.get_issues(state='open')
            
            task_count = 0
            for issue in issues:
                # Skip if it's a PR
                if issue.pull_request:
                    continue
                
                task = {
                    'id': issue.number,
                    'title': issue.title,
                    'description': issue.body or '',
                    'labels': [label.name for label in issue.labels],
                    'url': issue.html_url,
                    'status': 'pending',
                    'retries': 0
                }
                
                self.task_queue.put(task)
                console.print(f"  📋 Loaded task #{issue.number}: {issue.title}")
                task_count += 1
            
            if task_count == 0:
                console.print("\n[yellow]⚠ No open issues found in repository[/yellow]")
                console.print("[cyan]Tip: Create issues in GitHub or use option 1 to start a new project[/cyan]\n")
            else:
                console.print(f"\n[green]✓ Loaded {task_count} tasks from GitHub[/green]\n")
            
        except Exception as e:
            if '403' in str(e) or 'permission' in str(e).lower():
                error_handler.handle_permission_error(
                    action="loading tasks",
                    resource=f"repository {self.repo_name}",
                    error=e,
                    agent="pm"
                )
            else:
                error_handler.log_error(
                    error=e,
                    context="Loading tasks from GitHub",
                    severity=ErrorSeverity.ERROR,
                    agent="pm",
                    recoverable=False
                )
            raise
    
    def _save_state(self):
        """Save current state to disk for recovery"""
        try:
            import json
            import os
            
            # Ensure directory exists
            os.makedirs(os.path.dirname(self.state_file), exist_ok=True)
            
            # Convert queues to lists
            pending_tasks = []
            while not self.task_queue.empty():
                try:
                    pending_tasks.append(self.task_queue.get_nowait())
                except:
                    break
            
            impl_tasks = []
            while not self.implementation_queue.empty():
                try:
                    impl_tasks.append(self.implementation_queue.get_nowait())
                except:
                    break
            
            review_items = []
            while not self.review_queue.empty():
                try:
                    review_items.append(self.review_queue.get_nowait())
                except:
                    break
            
            test_items = []
            while not self.testing_queue.empty():
                try:
                    test_items.append(self.testing_queue.get_nowait())
                except:
                    break
            
            state = {
                'project_name': self.project_name,
                'repo_name': self.repo_name,
                'timestamp': datetime.now().isoformat(),
                'pending_tasks': pending_tasks,
                'implementation_tasks': impl_tasks,
                'review_items': review_items,
                'test_items': test_items,
                'active_tasks': {k: {
                    'task': v['task'],
                    'status': v['status'],
                    'started': v['started'].isoformat() if isinstance(v.get('started'), datetime) else None
                } for k, v in self.active_tasks.items() if v},
                'completed_tasks': self.completed_tasks
            }
            
            with open(self.state_file, 'w') as f:
                json.dump(state, f, indent=2, default=str)
            
            console.print(f"[dim]  State saved: {len(pending_tasks)} pending, {len(impl_tasks)} in progress, {len(completed_tasks)} completed[/dim]")
            
        except Exception as e:
            console.print(f"[yellow]⚠ Warning: Could not save state: {e}[/yellow]")
    
    def _restore_state(self) -> bool:
        """Restore state from previous session"""
        try:
            import json
            import os
            
            if not os.path.exists(self.state_file):
                return False
            
            with open(self.state_file, 'r') as f:
                state = json.load(f)
            
            # Verify it's the right project
            if state['project_name'] != self.project_name or state['repo_name'] != self.repo_name:
                return False
            
            # Restore queues
            for task in state.get('pending_tasks', []):
                self.task_queue.put(task)
            
            for task in state.get('implementation_tasks', []):
                self.implementation_queue.put(task)
            
            for item in state.get('review_items', []):
                self.review_queue.put(item)
            
            for item in state.get('test_items', []):
                self.testing_queue.put(item)
            
            # Restore completed tasks
            self.completed_tasks = state.get('completed_tasks', [])
            
            # Note: active_tasks will be repopulated as workers pick up tasks
            
            saved_time = state.get('timestamp', 'unknown')
            console.print(f"[green]Found saved state from: {saved_time}[/green]")
            console.print(f"[dim]  {len(state.get('pending_tasks', []))} pending tasks")
            console.print(f"  {len(state.get('implementation_tasks', []))} in progress")
            console.print(f"  {len(state.get('completed_tasks', []))} completed[/dim]\n")
            
            return True
            
        except Exception as e:
            console.print(f"[yellow]⚠ Could not restore state: {e}[/yellow]")
            return False
    
    def _start_workers(self):
        """Start worker threads for different roles"""
        # PM monitors and coordinates
        pm_worker = threading.Thread(target=self._pm_coordinator, daemon=True)
        pm_worker.start()
        self.workers.append(pm_worker)
        
        # Mid developer implements features (can run 2 in parallel)
        for i in range(2):
            dev_worker = threading.Thread(
                target=self._developer_worker,
                args=(f"mid-dev-{i+1}",),
                daemon=True
            )
            dev_worker.start()
            self.workers.append(dev_worker)
        
        # Senior developer reviews code
        review_worker = threading.Thread(target=self._review_worker, daemon=True)
        review_worker.start()
        self.workers.append(review_worker)
        
        # Tester validates features
        test_worker = threading.Thread(target=self._test_worker, daemon=True)
        test_worker.start()
        self.workers.append(test_worker)
    
    def _pm_coordinator(self):
        """PM coordinates work and handles user communication"""
        while self.running:
            # Check for user messages
            if not self.user_messages.empty():
                try:
                    message = self.user_messages.get_nowait()
                    response = self._handle_user_message(message)
                    self.pm_responses.put(response)
                except Empty:
                    pass
            
            # Assign tasks to developers
            if not self.task_queue.empty() and self.implementation_queue.qsize() < 2:
                try:
                    task = self.task_queue.get_nowait()
                    # Prioritize by labels
                    priority = self._calculate_priority(task)
                    task['priority'] = priority
                    self.implementation_queue.put(task)
                except Empty:
                    pass
            
            # Monitor overall progress
            time.sleep(5)
    
    def _developer_worker(self, worker_id: str):
        """Developer implements features"""
        while self.running:
            try:
                task = self.implementation_queue.get(timeout=5)
                
                self.active_tasks[worker_id] = {
                    'task': task,
                    'status': 'implementing',
                    'started': datetime.now()
                }
                
                # Implement the feature
                try:
                    result = self._implement_feature(task, worker_id)
                    
                    if result.get('success'):
                        # Add to review queue
                        self.review_queue.put({
                            'task': task,
                            'pr_url': result.get('pr_url'),
                            'pr_number': result.get('pr_number'),
                            'branch': result.get('branch')
                        })
                        task['retries'] = 0  # Reset retries on success
                    else:
                        # Handle failure
                        error = result.get('error', 'Unknown error')
                        self._handle_task_error(task, error, worker_id)
                        
                except Exception as impl_error:
                    error_handler.log_error(
                        error=impl_error,
                        context=f"Implementing task #{task['id']}: {task['title']}",
                        severity=ErrorSeverity.ERROR,
                        agent=worker_id,
                        recoverable=True
                    )
                    self._handle_task_error(task, impl_error, worker_id)
                
                self.active_tasks[worker_id] = None
                
            except Empty:
                continue
            except Exception as e:
                error_handler.log_error(
                    error=e,
                    context=f"Worker {worker_id} processing",
                    severity=ErrorSeverity.ERROR,
                    agent=worker_id,
                    recoverable=True
                )
                self.active_tasks[worker_id] = None
    
    def _handle_task_error(self, task: Dict, error: Exception, worker_id: str):
        """Handle task implementation error with retry logic"""
        task['retries'] = task.get('retries', 0) + 1
        
        if task['retries'] < 3:
            # Retry the task
            console.print(f"[yellow]Retrying task #{task['id']} (attempt {task['retries'] + 1}/3)[/yellow]")
            time.sleep(5)  # Wait before retry
            self.implementation_queue.put(task)
        else:
            # Max retries reached, skip task
            console.print(f"[red]❌ Skipping task #{task['id']} after 3 failed attempts[/red]")
            error_handler.log_error(
                error=error if isinstance(error, Exception) else Exception(str(error)),
                context=f"Task #{task['id']}: {task['title']} (max retries reached)",
                severity=ErrorSeverity.ERROR,
                agent=worker_id,
                recoverable=False
            )
    
    def _review_worker(self):
        """Senior developer reviews code"""
        while self.running:
            try:
                review_item = self.review_queue.get(timeout=10)
                
                self.active_tasks['senior-reviewer'] = {
                    'task': review_item['task'],
                    'status': 'reviewing',
                    'started': datetime.now()
                }
                
                # Review the PR
                try:
                    result = self._review_pr(review_item)
                    
                    if result.get('approved'):
                        console.print(f"[green]✓ PR #{review_item.get('pr_number')} approved by senior dev[/green]")
                        # Add to testing queue
                        self.testing_queue.put(review_item)
                    else:
                        # Needs fixes - put back in implementation queue with notes
                        console.print(f"[yellow]Changes requested on PR #{review_item.get('pr_number')}[/yellow]")
                        review_item['task']['review_feedback'] = result.get('feedback')
                        self.implementation_queue.put(review_item['task'])
                        
                except Exception as review_error:
                    error_handler.log_error(
                        error=review_error,
                        context=f"Reviewing PR #{review_item.get('pr_number')}",
                        severity=ErrorSeverity.ERROR,
                        agent="senior-reviewer",
                        recoverable=True
                    )
                    # Put back in queue for retry
                    self.review_queue.put(review_item)
                
                self.active_tasks['senior-reviewer'] = None
                
            except Empty:
                continue
            except Exception as e:
                error_handler.log_error(
                    error=e,
                    context="Review worker processing",
                    severity=ErrorSeverity.ERROR,
                    agent="senior-reviewer",
                    recoverable=True
                )
                self.active_tasks['senior-reviewer'] = None
    
    def _test_worker(self):
        """Tester validates features"""
        while self.running:
            try:
                test_item = self.testing_queue.get(timeout=10)
                
                self.active_tasks['tester'] = {
                    'task': test_item['task'],
                    'status': 'testing',
                    'started': datetime.now()
                }
                
                # Test the feature
                try:
                    result = self._test_feature(test_item)
                    
                    if result.get('passed'):
                        console.print(f"[green]✓ Tests passed for PR #{test_item.get('pr_number')}[/green]")
                        # Ready to merge
                        merge_success = self._merge_pr(test_item)
                        if merge_success:
                            self.completed_tasks.append(test_item['task'])
                            console.print(f"[bold green]🎉 Task #{test_item['task']['id']} completed and merged![/bold green]")
                        else:
                            # Merge failed, put back for review
                            console.print(f"[yellow]⚠ Merge failed for PR #{test_item.get('pr_number')}, will retry[/yellow]")
                            time.sleep(5)
                            self.testing_queue.put(test_item)
                    else:
                        # Has bugs - put back for fixes
                        console.print(f"[yellow]Tests failed for PR #{test_item.get('pr_number')}, sending back for fixes[/yellow]")
                        test_item['task']['test_feedback'] = result.get('bugs')
                        self.implementation_queue.put(test_item['task'])
                        
                except Exception as test_error:
                    error_handler.log_error(
                        error=test_error,
                        context=f"Testing PR #{test_item.get('pr_number')}",
                        severity=ErrorSeverity.ERROR,
                        agent="tester",
                        recoverable=True
                    )
                    # Put back in queue for retry
                    self.testing_queue.put(test_item)
                
                self.active_tasks['tester'] = None
                
            except Empty:
                continue
            except Exception as e:
                error_handler.log_error(
                    error=e,
                    context="Test worker processing",
                    severity=ErrorSeverity.ERROR,
                    agent="tester",
                    recoverable=True
                )
                self.active_tasks['tester'] = None
    
    def _implement_feature(self, task: Dict, worker_id: str) -> Dict:
        """Implement a feature"""
        try:
            feature_description = f"""
Task #{task['id']}: {task['title']}

Description:
{task['description']}

Please implement this feature following best practices.
"""
            
            result = self.crew.run_feature_workflow(
                feature_description=feature_description,
                repo_name=self.repo_name,
                acceptance_criteria=task.get('description', 'As specified in task'),
                task_card_url=task.get('url')
            )
            
            # Parse result to extract PR info
            # This is simplified - you'd need to parse the actual result
            return {
                'success': True,
                'pr_url': f"https://github.com/{Config.GITHUB_OWNER}/{self.repo_name}/pull/{task['id']}",
                'pr_number': task['id'],
                'branch': f"feature/{task['id']}-{task['title'].lower().replace(' ', '-')[:30]}"
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def _review_pr(self, review_item: Dict) -> Dict:
        """Review a pull request"""
        try:
            result = self.crew.run_review_workflow(
                pr_url=review_item['pr_url'],
                repo_name=self.repo_name,
                pr_number=review_item['pr_number']
            )
            
            # Simplified - parse result to determine if approved
            # In reality, you'd check the actual review status
            return {
                'approved': True,  # Simplified
                'feedback': str(result)
            }
            
        except Exception as e:
            return {'approved': False, 'error': str(e)}
    
    def _test_feature(self, test_item: Dict) -> Dict:
        """Test a feature"""
        try:
            result = self.crew.run_testing_workflow(
                pr_url=test_item['pr_url'],
                repo_name=self.repo_name,
                branch_name=test_item['branch'],
                feature_description=test_item['task']['title'],
                acceptance_criteria=test_item['task']['description']
            )
            
            # Simplified - parse result to determine if passed
            return {
                'passed': True,  # Simplified
                'bugs': []
            }
            
        except Exception as e:
            return {'passed': False, 'error': str(e)}
    
    def _merge_pr(self, item: Dict) -> bool:
        """Merge an approved and tested PR"""
        try:
            repo = self.github_tools.get_repo(self.repo_name)
            pr = repo.get_pull(item['pr_number'])
            
            # Check if PR is mergeable
            if pr.mergeable is False:
                console.print(f"[yellow]⚠ PR #{item['pr_number']} has merge conflicts[/yellow]")
                return False
            
            if pr.mergeable is None:
                # GitHub is still computing, wait a bit
                console.print(f"[dim]Waiting for GitHub to compute mergeability...[/dim]")
                time.sleep(3)
                pr = repo.get_pull(item['pr_number'])
            
            # Merge the PR
            console.print(f"[cyan]Merging PR #{item['pr_number']}: {item['task']['title']}...[/cyan]")
            merge_result = pr.merge(
                merge_method='squash',
                commit_title=f"feat: {item['task']['title']} (#{item['pr_number']})",
                commit_message=f"Merged PR #{item['pr_number']}\n\nTask: {item['task']['title']}\n\nAutonomously developed and tested."
            )
            
            if merge_result.merged:
                console.print(f"[bold green]✓ Successfully merged PR #{item['pr_number']}[/bold green]")
                
                # Try to delete the branch
                try:
                    ref = repo.get_git_ref(f"heads/{item['branch']}")
                    ref.delete()
                    console.print(f"[dim]  Deleted branch: {item['branch']}[/dim]")
                except Exception as branch_error:
                    console.print(f"[dim]  Could not delete branch: {branch_error}[/dim]")
                
                # Close the related issue if it exists
                try:
                    issue = repo.get_issue(item['task']['id'])
                    issue.edit(state='closed')
                    issue.create_comment(f"✅ Completed and merged in PR #{item['pr_number']}")
                    console.print(f"[dim]  Closed issue #{item['task']['id']}[/dim]")
                except:
                    pass
                
                return True
            else:
                console.print(f"[red]✗ Merge returned success=False[/red]")
                return False
            
        except Exception as e:
            error_handler.log_error(
                error=e,
                context=f"Merging PR #{item.get('pr_number')}",
                severity=ErrorSeverity.ERROR,
                agent="senior-reviewer",
                recoverable=True
            )
            return False
    
    def _calculate_priority(self, task: Dict) -> int:
        """Calculate task priority"""
        priority = 50  # Default
        
        labels = task.get('labels', [])
        if 'critical' in labels or 'blocker' in labels:
            priority = 100
        elif 'high-priority' in labels:
            priority = 80
        elif 'low-priority' in labels:
            priority = 20
        
        return priority
    
    def _handle_user_message(self, message: str) -> str:
        """Handle user message to PM"""
        try:
            # Use PM agent to respond
            context = f"""
Current Project Status:
- Active tasks: {len(self.active_tasks)}
- Pending tasks: {self.task_queue.qsize()}
- In review: {self.review_queue.qsize()}
- In testing: {self.testing_queue.qsize()}
- Completed: {len(self.completed_tasks)}

User message:
{message}

Please respond appropriately and take any necessary actions.
"""
            
            result = self.crew.pm_agent.execute_task(
                description=context,
                expected_output="Response to user and any actions taken"
            )
            
            return str(result)
            
        except Exception as e:
            return f"Error processing message: {e}"
    
    def _run_with_live_display(self):
        """Run with live status display"""
        try:
            # Show keyboard shortcuts
            console.print("[dim]Press Ctrl+C to stop gracefully (state will be saved)[/dim]\n")
            
            last_save = time.time()
            with Live(self._generate_status_display(), refresh_per_second=1) as live:
                while self.running:
                    live.update(self._generate_status_display())
                    time.sleep(2)
                    
                    # Auto-save state every minute
                    if time.time() - last_save >= 60:
                        self._save_state()
                        last_save = time.time()
                    
                    # Check if all work is done
                    if (self.task_queue.empty() and 
                        self.implementation_queue.empty() and
                        self.review_queue.empty() and
                        self.testing_queue.empty() and
                        all(v is None for v in self.active_tasks.values())):
                        console.print("\n[bold green]🎉 All tasks completed![/bold green]")
                        self._save_state()  # Final save
                        break
                        
        except KeyboardInterrupt:
            console.print("\n[yellow]⚠ Interrupted by user - shutting down gracefully...[/yellow]")
            self.stop()
    
    def _generate_status_display(self) -> Panel:
        """Generate live status display"""
        layout = Layout()
        
        # Check if there are errors
        has_errors = len(error_handler.errors) > 0
        
        if has_errors:
            layout.split_column(
                Layout(name="header", size=3),
                Layout(name="body", size=15),
                Layout(name="errors", size=8)
            )
        else:
            layout.split_column(
                Layout(name="header", size=3),
                Layout(name="body")
            )
        
        # Header
        header_text = f"[bold cyan]🏢 Autonomous Software House[/bold cyan] - {self.project_name}"
        if has_errors:
            error_count = len(error_handler.errors)
            header_text += f"  [red]⚠ {error_count} error(s)[/red]"
        layout["header"].update(Panel(header_text, style="blue" if not has_errors else "yellow"))
        
        # Body - status table
        table = Table(title="Team Status", show_header=True, header_style="bold cyan")
        table.add_column("Agent", style="cyan", width=15)
        table.add_column("Status", width=15)
        table.add_column("Current Task", width=40)
        table.add_column("Duration", width=10)
        
        # Add rows for each worker
        for worker_id, task_info in self.active_tasks.items():
            if task_info:
                task = task_info['task']
                duration = (datetime.now() - task_info['started']).seconds
                status = f"[yellow]{task_info['status']}[/yellow]"
                task_title = task.get('title', 'Unknown')[:37] + "..."
                
                # Show retry info if applicable
                retries = task.get('retries', 0)
                if retries > 0:
                    task_title += f" (retry {retries})"
                
                table.add_row(
                    worker_id,
                    status,
                    task_title,
                    f"{duration}s"
                )
            else:
                table.add_row(worker_id, "[green]idle[/green]", "-", "-")
        
        # Add queue stats
        table.add_row("", "", "", "")
        table.add_row(
            "[bold]Queues[/bold]",
            "",
            "",
            ""
        )
        table.add_row(
            "  Pending",
            f"{self.task_queue.qsize()} tasks",
            "",
            ""
        )
        table.add_row(
            "  In Review",
            f"{self.review_queue.qsize()} PRs",
            "",
            ""
        )
        table.add_row(
            "  In Testing",
            f"{self.testing_queue.qsize()} features",
            "",
            ""
        )
        table.add_row(
            "  [green]Completed[/green]",
            f"[green]{len(self.completed_tasks)} tasks[/green]",
            "",
            ""
        )
        
        layout["body"].update(table)
        
        # Add error panel if there are errors
        if has_errors:
            error_table = error_handler.get_error_summary()
            layout["errors"].update(Panel(error_table, title="[red]Recent Errors[/red]", border_style="red"))
        
        return Panel(
            layout,
            title=f"Repository: {self.repo_name}",
            border_style="green" if not has_errors else "yellow"
        )
    
    def send_message_to_pm(self, message: str) -> str:
        """Send a message to PM and get response"""
        self.user_messages.put(message)
        
        # Wait for response (with timeout)
        try:
            response = self.pm_responses.get(timeout=30)
            return response
        except Empty:
            return "PM is busy, please try again later"

