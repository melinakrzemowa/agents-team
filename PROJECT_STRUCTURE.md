# 📁 Project Structure

This document explains the organization and purpose of each file in the AI Software House project.

## Overview

```
melina_krzemowa/
├── config/                      # Agent and task configurations
├── src/                         # Main application code
├── scripts/                     # Helper scripts
├── workspace/                   # Working directory (auto-created)
├── Documentation files
└── Configuration files
```

## Detailed Structure

### Configuration Files

```
├── .env                         # Environment variables (YOU CREATE THIS)
├── env.template                 # Template for .env file
├── .gitignore                   # Git ignore patterns
├── requirements.txt             # Python dependencies
└── README.md                    # Main documentation
```

**Key files to edit:**

- `.env` - Your API keys and configuration (create from `env.template`)

### Documentation

```
├── README.md                    # Main documentation
├── SETUP_GUIDE.md              # Detailed setup instructions
├── QUICKSTART.md               # 5-minute quick start
└── PROJECT_STRUCTURE.md        # This file
```

### Agent Configuration (`config/`)

```
config/
├── agents.yaml                  # Agent personalities and behaviors
└── tasks.yaml                   # Task templates and workflows
```

**`agents.yaml`** - Defines each agent:

- Role and responsibilities
- Personality and backstory
- Capabilities and limitations
- Iteration limits

**`tasks.yaml`** - Defines task templates:

- PM planning tasks
- Feature implementation tasks
- Code review tasks
- Testing tasks
- Merge tasks

### Source Code (`src/`)

```
src/
├── __init__.py                 # Package initialization
├── config.py                   # Configuration management
├── crew.py                     # Crew orchestration
├── main.py                     # CLI interface
├── agents/                     # Agent definitions
│   ├── __init__.py
│   ├── pm_agent.py            # Product Manager
│   ├── mid_developer_agent.py  # Mid-level Developer
│   ├── senior_developer_agent.py # Senior Developer
│   └── tester_agent.py        # QA Tester
└── tools/                      # Tools for agents
    ├── __init__.py
    ├── github_tools.py         # GitHub API integration
    ├── code_execution_tools.py # Run and test code
    └── browser_testing_tools.py # Web testing
```

### Scripts (`scripts/`)

```
scripts/
└── setup_github.py             # GitHub verification helper
```

### Working Directory (`workspace/`)

This directory is created automatically when you run the application:

```
workspace/                       # Auto-created
├── [repo-name]/                # Cloned repositories
├── screenshots/                # Browser test screenshots
└── [temp files]                # Temporary files
```

**Note:** This directory is in `.gitignore` and not committed.

---

## File Purposes

### Core Application Files

#### `src/config.py`

- Loads environment variables from `.env`
- Manages model selection (GPT vs Claude)
- Validates configuration
- Provides LLM instances to agents

#### `src/crew.py`

- Orchestrates the multi-agent team
- Creates and manages tasks
- Coordinates workflows:
  - Planning workflow
  - Feature implementation workflow
  - Code review workflow
  - Testing workflow
- Handles agent communication

#### `src/main.py`

- Command-line interface
- Interactive mode for talking to PM
- Direct commands (plan, implement, etc.)
- User interaction and prompts

### Agent Files

#### `src/agents/pm_agent.py`

**Product Manager Agent**

- Takes user requirements
- Creates project plans
- Manages GitHub projects and issues
- Coordinates team activities
- Asks clarifying questions when needed

**Tools available:**

- Create repositories
- Create/update project cards
- List files
- Get file content

#### `src/agents/mid_developer_agent.py`

**Mid-Level Developer Agent**

- Implements features
- Creates branches
- Makes commits
- Opens pull requests
- Responds to code review feedback

**Tools available:**

- Create branches
- Commit files
- Create PRs
- Comment on PRs
- List/read repository files

#### `src/agents/senior_developer_agent.py`

**Senior Developer Agent**

- Reviews pull requests
- Provides constructive feedback
- Approves or requests changes
- Merges approved PRs
- Implements complex features

**Tools available:**

- Get PR details
- Review PRs
- Comment on PRs
- Merge PRs
- Commit files (for complex features)

#### `src/agents/tester_agent.py`

**QA Tester Agent**

- Tests implemented features
- Runs code execution
- Performs browser testing
- Creates bug reports
- Verifies acceptance criteria

**Tools available:**

- Execute Python/JavaScript code
- Run tests
- Browser automation (Playwright)
- Take screenshots
- Create issues for bugs

### Tool Files

#### `src/tools/github_tools.py`

**GitHub Integration**

Functions:

- `create_repository()` - Create new repos
- `create_branch()` - Create feature branches
- `commit_file()` - Commit changes
- `create_pull_request()` - Open PRs
- `review_pull_request()` - Submit reviews
- `merge_pull_request()` - Merge approved PRs
- `comment_on_pr()` - Add comments
- `get_pr_details()` - Fetch PR information
- `list_repository_files()` - Browse repo
- `get_file_content()` - Read files
- `create_project_card()` - Create issues
- `update_project_card()` - Update issues

#### `src/tools/code_execution_tools.py`

**Code Execution**

Functions:

- `execute_python_code()` - Run Python code
- `execute_javascript_code()` - Run JavaScript code
- `run_tests()` - Execute test suites
- `setup_environment()` - Install dependencies
- `run_application()` - Start applications

Features:

- Timeout protection
- Error handling
- Local or Docker execution
- Output capture

#### `src/tools/browser_testing_tools.py`

**Browser Testing**

Functions:

- `open_browser()` - Start browser instance
- `navigate_to_url()` - Go to URL
- `click_element()` - Click elements
- `fill_form_field()` - Fill forms
- `take_screenshot()` - Capture screenshots
- `verify_element_exists()` - Check element presence
- `verify_text_present()` - Check text
- `get_page_content()` - Get HTML
- `run_accessibility_check()` - Basic a11y checks

Uses Playwright for:

- Chromium, Firefox, or WebKit
- Headless or visible mode
- Screenshot capture

---

## Configuration Files

### `config/agents.yaml`

Define agent behaviors:

```yaml
pm_agent:
  role: Product Manager and Team Lead
  goal: Coordinate team and manage projects
  backstory: Experienced PM with 10+ years...
  max_iterations: 15
  allow_delegation: true
```

**You can customize:**

- Agent personalities
- Goals and objectives
- Iteration limits
- Delegation permissions

### `config/tasks.yaml`

Define task templates:

```yaml
feature_implementation:
  description: >
    Implement the following feature: {feature_description}
    Steps to follow:
    1. Create feature branch
    2. Implement code
    ...
  expected_output: >
    - Feature branch name
    - PR URL
    ...
  agent: mid_developer
```

**Task types:**

- PM planning
- Feature implementation
- Code review
- PR fixes
- Testing
- Merging

---

## Environment Variables (`.env`)

### Required Variables

```env
# AI Provider (need at least one)
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...

# GitHub Access (required)
GITHUB_TOKEN=ghp_...
GITHUB_OWNER=your-username
```

### Model Configuration

```env
# Choose models for each agent
MID_DEVELOPER_MODEL=gpt-4o-mini
SENIOR_DEVELOPER_MODEL=gpt-4o
PM_MODEL=gpt-4o
TESTER_MODEL=gpt-4o-mini
```

### Optional Configuration

```env
# Model temperatures (0.0-1.0)
MID_DEVELOPER_TEMPERATURE=0.7

# Browser testing
BROWSER_TYPE=chromium
BROWSER_HEADLESS=true

# System settings
WORK_DIR=./workspace
VERBOSE=true
```

---

## Data Flow

### New Project Workflow

```
User Requirements
    ↓
PM Agent (planning)
    ↓
GitHub Project + Issues
    ↓
Task Cards Created
```

### Feature Implementation Workflow

```
Task Card
    ↓
Mid Developer (implementation)
    ↓
Feature Branch + Code
    ↓
Pull Request
    ↓
Senior Developer (review)
    ↓
Approval/Changes Requested
    ↓
Mid Developer (fixes if needed)
    ↓
QA Tester (testing)
    ↓
Test Report
    ↓
Senior Developer (merge)
    ↓
Feature Complete
```

---

## Extending the System

### Adding New Agents

1. Create file in `src/agents/`
2. Define agent with role, goal, backstory
3. Assign tools
4. Configure model
5. Import in `src/agents/__init__.py`

### Adding New Tools

1. Create function in appropriate tool file
2. Use `@tool` decorator
3. Document parameters and returns
4. Import in `src/tools/__init__.py`
5. Add to relevant agents

### Adding New Tasks

1. Define in `config/tasks.yaml`
2. Create task creation method in `src/crew.py`
3. Add workflow method if needed
4. Add CLI option in `src/main.py`

### Customizing Workflows

Edit `src/crew.py`:

- Add new workflow methods
- Combine existing tasks
- Add conditional logic
- Implement parallel execution

---

## Best Practices

### File Organization

- ✅ Keep agent logic in `agents/`
- ✅ Keep tools in `tools/`
- ✅ Keep configuration in `config/`
- ✅ Don't mix concerns

### Configuration

- ✅ Use `.env` for secrets
- ✅ Use YAML for structure
- ✅ Document all options
- ✅ Provide sensible defaults

### Code Style

- ✅ Docstrings for all functions
- ✅ Type hints where helpful
- ✅ Error handling
- ✅ Logging for debugging

---

## Common Locations

**Add new API key:**

- `.env` file

**Change agent behavior:**

- `config/agents.yaml`

**Add new task type:**

- `config/tasks.yaml`

**Add new tool:**

- `src/tools/[category]_tools.py`

**Change CLI interface:**

- `src/main.py`

**Modify workflows:**

- `src/crew.py`

**View logs:**

- Console output (set `VERBOSE=true`)

**Test screenshots:**

- `workspace/screenshots/`

**Cloned repos:**

- `workspace/[repo-name]/`

---

This structure is designed to be modular, maintainable, and easy to extend. Each component has a clear purpose and well-defined interfaces.
