"""
Code execution and testing tools for running and validating code
"""

import os
import subprocess
import tempfile
from typing import Optional, Dict, Any
from pathlib import Path
from crewai.tools import tool
from dotenv import load_dotenv

load_dotenv()


class CodeExecutionTools:
    """Tools for executing and testing code"""
    
    def __init__(self):
        self.work_dir = os.getenv("WORK_DIR", "./workspace")
        self.use_docker = os.getenv("USE_DOCKER", "false").lower() == "true"
        os.makedirs(self.work_dir, exist_ok=True)
    
    def _execute_in_sandbox(self, code: str, language: str, work_dir: str) -> Dict[str, Any]:
        """Execute code in a sandbox environment"""
        if self.use_docker:
            return self._execute_in_docker(code, language, work_dir)
        else:
            return self._execute_locally(code, language, work_dir)
    
    def _execute_locally(self, code: str, language: str, work_dir: str) -> Dict[str, Any]:
        """Execute code locally"""
        try:
            if language == "python":
                result = subprocess.run(
                    ["python3", "-c", code],
                    cwd=work_dir,
                    capture_output=True,
                    text=True,
                    timeout=30
                )
            elif language == "javascript":
                result = subprocess.run(
                    ["node", "-e", code],
                    cwd=work_dir,
                    capture_output=True,
                    text=True,
                    timeout=30
                )
            else:
                return {
                    "success": False,
                    "error": f"Unsupported language: {language}"
                }
            
            return {
                "success": result.returncode == 0,
                "stdout": result.stdout,
                "stderr": result.stderr,
                "returncode": result.returncode
            }
        except subprocess.TimeoutExpired:
            return {
                "success": False,
                "error": "Execution timeout (30s limit)"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    def _execute_in_docker(self, code: str, language: str, work_dir: str) -> Dict[str, Any]:
        """Execute code in Docker container"""
        # TODO: Implement Docker execution for better isolation
        return self._execute_locally(code, language, work_dir)


@tool("Execute Python Code")
def execute_python_code(code: str, work_dir: Optional[str] = None) -> str:
    """
    Execute Python code and return the output.
    
    Args:
        code: Python code to execute
        work_dir: Working directory for execution (optional)
    
    Returns:
        Execution results including stdout, stderr, and status
    """
    tools = CodeExecutionTools()
    
    if work_dir is None:
        work_dir = tools.work_dir
    
    result = tools._execute_in_sandbox(code, "python", work_dir)
    
    if result["success"]:
        output = f"✓ Execution successful\n\nOutput:\n{result['stdout']}"
        if result['stderr']:
            output += f"\n\nWarnings:\n{result['stderr']}"
        return output
    else:
        error = result.get("error") or result.get("stderr", "Unknown error")
        return f"✗ Execution failed\n\nError:\n{error}"


@tool("Execute JavaScript Code")
def execute_javascript_code(code: str, work_dir: Optional[str] = None) -> str:
    """
    Execute JavaScript code using Node.js and return the output.
    
    Args:
        code: JavaScript code to execute
        work_dir: Working directory for execution (optional)
    
    Returns:
        Execution results including stdout, stderr, and status
    """
    tools = CodeExecutionTools()
    
    if work_dir is None:
        work_dir = tools.work_dir
    
    result = tools._execute_in_sandbox(code, "javascript", work_dir)
    
    if result["success"]:
        output = f"✓ Execution successful\n\nOutput:\n{result['stdout']}"
        if result['stderr']:
            output += f"\n\nWarnings:\n{result['stderr']}"
        return output
    else:
        error = result.get("error") or result.get("stderr", "Unknown error")
        return f"✗ Execution failed\n\nError:\n{error}"


@tool("Run Tests")
def run_tests(repo_path: str, test_command: Optional[str] = None) -> str:
    """
    Run tests in a repository.
    
    Args:
        repo_path: Path to the repository
        test_command: Custom test command (if not specified, tries common test commands)
    
    Returns:
        Test results
    """
    try:
        if not os.path.exists(repo_path):
            return f"Error: Repository path does not exist: {repo_path}"
        
        # If no test command specified, try to detect it
        if test_command is None:
            # Check for package.json (JavaScript/TypeScript)
            if os.path.exists(os.path.join(repo_path, "package.json")):
                test_command = "npm test"
            # Check for pytest (Python)
            elif os.path.exists(os.path.join(repo_path, "pytest.ini")) or \
                 os.path.exists(os.path.join(repo_path, "setup.py")):
                test_command = "pytest"
            # Check for requirements.txt with pytest
            elif os.path.exists(os.path.join(repo_path, "requirements.txt")):
                with open(os.path.join(repo_path, "requirements.txt"), "r") as f:
                    if "pytest" in f.read():
                        test_command = "pytest"
            else:
                test_command = "python -m unittest discover"
        
        # Run the tests
        result = subprocess.run(
            test_command.split(),
            cwd=repo_path,
            capture_output=True,
            text=True,
            timeout=300  # 5 minutes timeout for tests
        )
        
        output = f"Test Command: {test_command}\n"
        output += f"Exit Code: {result.returncode}\n\n"
        
        if result.returncode == 0:
            output += "✓ All tests passed!\n\n"
        else:
            output += "✗ Some tests failed\n\n"
        
        output += f"Output:\n{result.stdout}\n"
        
        if result.stderr:
            output += f"\nErrors/Warnings:\n{result.stderr}"
        
        return output
        
    except subprocess.TimeoutExpired:
        return "Error: Test execution timeout (5 minutes limit)"
    except Exception as e:
        return f"Error running tests: {str(e)}"


@tool("Setup Development Environment")
def setup_environment(repo_path: str) -> str:
    """
    Setup development environment for a repository.
    
    Args:
        repo_path: Path to the repository
    
    Returns:
        Setup results
    """
    try:
        if not os.path.exists(repo_path):
            return f"Error: Repository path does not exist: {repo_path}"
        
        output = "Setting up development environment...\n\n"
        
        # Python setup
        if os.path.exists(os.path.join(repo_path, "requirements.txt")):
            output += "Installing Python dependencies...\n"
            result = subprocess.run(
                ["pip", "install", "-r", "requirements.txt"],
                cwd=repo_path,
                capture_output=True,
                text=True,
                timeout=300
            )
            
            if result.returncode == 0:
                output += "✓ Python dependencies installed\n"
            else:
                output += f"✗ Error installing Python dependencies:\n{result.stderr}\n"
        
        # Node.js setup
        if os.path.exists(os.path.join(repo_path, "package.json")):
            output += "\nInstalling Node.js dependencies...\n"
            result = subprocess.run(
                ["npm", "install"],
                cwd=repo_path,
                capture_output=True,
                text=True,
                timeout=300
            )
            
            if result.returncode == 0:
                output += "✓ Node.js dependencies installed\n"
            else:
                output += f"✗ Error installing Node.js dependencies:\n{result.stderr}\n"
        
        output += "\n✓ Environment setup complete"
        return output
        
    except subprocess.TimeoutExpired:
        return "Error: Setup timeout (5 minutes limit)"
    except Exception as e:
        return f"Error setting up environment: {str(e)}"


@tool("Run Application")
def run_application(repo_path: str, command: str, timeout: int = 60) -> str:
    """
    Run an application from a repository.
    
    Args:
        repo_path: Path to the repository
        command: Command to run the application
        timeout: Timeout in seconds (default: 60)
    
    Returns:
        Application output
    """
    try:
        if not os.path.exists(repo_path):
            return f"Error: Repository path does not exist: {repo_path}"
        
        result = subprocess.run(
            command.split(),
            cwd=repo_path,
            capture_output=True,
            text=True,
            timeout=timeout
        )
        
        output = f"Command: {command}\n"
        output += f"Exit Code: {result.returncode}\n\n"
        
        if result.stdout:
            output += f"Output:\n{result.stdout}\n"
        
        if result.stderr:
            output += f"\nErrors/Warnings:\n{result.stderr}"
        
        return output
        
    except subprocess.TimeoutExpired:
        return f"Application stopped after {timeout} seconds (timeout)"
    except Exception as e:
        return f"Error running application: {str(e)}"

