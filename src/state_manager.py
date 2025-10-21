"""
State Manager - Persist conversation and project state between sessions
"""

import os
import json
from datetime import datetime
from typing import Dict, Any, Optional, List
from pathlib import Path


class StateManager:
    """Manages project state persistence across sessions"""
    
    def __init__(self, state_dir: str = "./workspace/.state"):
        self.state_dir = Path(state_dir)
        self.state_dir.mkdir(parents=True, exist_ok=True)
        self.current_project_file = self.state_dir / "current_project.json"
        self.projects_file = self.state_dir / "projects.json"
        self.conversation_file = self.state_dir / "conversation_history.json"
    
    def save_current_project(self, project_data: Dict[str, Any]) -> None:
        """Save current project information"""
        project_data["last_updated"] = datetime.now().isoformat()
        
        with open(self.current_project_file, "w") as f:
            json.dump(project_data, f, indent=2)
        
        # Also add to projects history
        self._add_to_history(project_data)
    
    def load_current_project(self) -> Optional[Dict[str, Any]]:
        """Load current project information"""
        if not self.current_project_file.exists():
            return None
        
        try:
            with open(self.current_project_file, "r") as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading current project: {e}")
            return None
    
    def _add_to_history(self, project_data: Dict[str, Any]) -> None:
        """Add project to history"""
        projects = []
        
        if self.projects_file.exists():
            try:
                with open(self.projects_file, "r") as f:
                    projects = json.load(f)
            except:
                projects = []
        
        # Update or append
        project_id = project_data.get("repo_name") or project_data.get("name")
        existing = next((p for p in projects if p.get("repo_name") == project_id or p.get("name") == project_id), None)
        
        if existing:
            existing.update(project_data)
        else:
            projects.append(project_data)
        
        with open(self.projects_file, "w") as f:
            json.dump(projects, f, indent=2)
    
    def get_project_history(self) -> List[Dict[str, Any]]:
        """Get all project history"""
        if not self.projects_file.exists():
            return []
        
        try:
            with open(self.projects_file, "r") as f:
                return json.load(f)
        except:
            return []
    
    def save_conversation(self, message: str, role: str = "user", metadata: Optional[Dict] = None) -> None:
        """Save conversation message"""
        conversations = []
        
        if self.conversation_file.exists():
            try:
                with open(self.conversation_file, "r") as f:
                    conversations = json.load(f)
            except:
                conversations = []
        
        conversations.append({
            "timestamp": datetime.now().isoformat(),
            "role": role,
            "message": message,
            "metadata": metadata or {}
        })
        
        # Keep only last 100 messages
        conversations = conversations[-100:]
        
        with open(self.conversation_file, "w") as f:
            json.dump(conversations, f, indent=2)
    
    def get_conversation_history(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent conversation history"""
        if not self.conversation_file.exists():
            return []
        
        try:
            with open(self.conversation_file, "r") as f:
                conversations = json.load(f)
                return conversations[-limit:]
        except:
            return []
    
    def clear_current_project(self) -> None:
        """Clear current project state"""
        if self.current_project_file.exists():
            self.current_project_file.unlink()
    
    def get_resume_context(self) -> Optional[str]:
        """Get context string for resuming a project"""
        project = self.load_current_project()
        if not project:
            return None
        
        context = f"""
Previous Session Context:
- Project: {project.get('name', 'Unknown')}
- Repository: {project.get('repo_name', 'Unknown')}
- Last Updated: {project.get('last_updated', 'Unknown')}
- Status: {project.get('status', 'In Progress')}

Tasks:
{self._format_tasks(project.get('tasks', []))}

Recent Activity:
{self._format_recent_activity(project.get('recent_activity', []))}
"""
        return context
    
    def _format_tasks(self, tasks: List[Dict]) -> str:
        """Format tasks for display"""
        if not tasks:
            return "  No tasks recorded"
        
        lines = []
        for task in tasks[:10]:  # Show last 10 tasks
            status = task.get('status', 'unknown')
            title = task.get('title', 'Untitled')
            lines.append(f"  - [{status}] {title}")
        
        return "\n".join(lines)
    
    def _format_recent_activity(self, activities: List[str]) -> str:
        """Format recent activity"""
        if not activities:
            return "  No recent activity"
        
        return "\n".join(f"  - {activity}" for activity in activities[-5:])


# Global instance
_state_manager = None


def get_state_manager() -> StateManager:
    """Get or create global state manager instance"""
    global _state_manager
    if _state_manager is None:
        _state_manager = StateManager()
    return _state_manager

