# 🏢 AI Software House

An autonomous AI-powered software development team using CrewAI, featuring multiple specialized agents working together like a real software house.

## 🎯 Overview

This project creates a fully functional AI development team with:

- **👔 Product Manager**: Coordinates work, manages GitHub projects, and communicates with you
- **💻 Mid-Level Developer**: Implements features using more cost-effective models
- **🎯 Senior Developer/Architect**: Reviews code, approves PRs, and handles complex tasks using premium models
- **🧪 QA Tester**: Tests features manually, runs code, performs browser testing

## ✨ Features

- ✅ **Multi-agent collaboration** with different AI models per role
- ✅ **GitHub integration** - Full gitflow workflow with branches, PRs, reviews, and merges
- ✅ **GitHub Projects** - Automatic task tracking and project management
- ✅ **Code review workflow** - Senior dev reviews and approves PRs before merging
- ✅ **Interactive CLI** - Talk to your PM through the command line
- ✅ **Browser testing** - Automated web testing using Playwright
- ✅ **Code execution** - Run and test code safely
- ✅ **Mixed model support** - Use GPT-4/5, Claude, or mix different models
- ✅ **Non-blocking workflow** - Team works autonomously, only asking for critical input

## 🚀 Quick Start

### 1. Prerequisites

- Python 3.9 or higher
- Node.js 16+ (for browser testing)
- Git
- GitHub account
- OpenAI API key and/or Anthropic API key

### 2. Installation

```bash
# Clone the repository
cd melina_krzemowa

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers (for testing)
playwright install chromium
```

### 3. Configuration

Copy the environment template and fill in your credentials:

```bash
cp env.template .env
```

Edit `.env` and configure the following:

#### Required Settings

```env
# OpenAI API Key (required if using GPT models)
OPENAI_API_KEY=sk-your-openai-api-key-here

# Anthropic API Key (required if using Claude models)
ANTHROPIC_API_KEY=sk-ant-your-anthropic-api-key-here

# GitHub Personal Access Token (required)
GITHUB_TOKEN=ghp_your-github-personal-access-token-here

# GitHub Username or Organization (required)
GITHUB_OWNER=your-github-username
```

#### Model Selection (Optional)

Choose which models your agents should use:

```env
# Using OpenAI models
MID_DEVELOPER_MODEL=gpt-4o-mini      # Cost-effective for routine tasks
SENIOR_DEVELOPER_MODEL=gpt-4o        # Premium for reviews and complex work
PM_MODEL=gpt-4o
TESTER_MODEL=gpt-4o-mini

# OR using Claude models
# MID_DEVELOPER_MODEL=claude-3-haiku-20240307
# SENIOR_DEVELOPER_MODEL=claude-3-5-sonnet-20241022
# PM_MODEL=claude-3-5-sonnet-20241022
# TESTER_MODEL=claude-3-haiku-20240307

# Or mix and match!
# MID_DEVELOPER_MODEL=gpt-4o-mini
# SENIOR_DEVELOPER_MODEL=claude-3-5-sonnet-20241022
```

### 4. Setting Up API Keys

#### OpenAI API Key

1. Go to [OpenAI API Keys](https://platform.openai.com/api-keys)
2. Click "Create new secret key"
3. Name it (e.g., "AI Software House")
4. Copy the key and add to `.env` as `OPENAI_API_KEY`
5. Add credits to your OpenAI account if needed

#### Anthropic API Key

1. Go to [Anthropic Console](https://console.anthropic.com/settings/keys)
2. Click "Create Key"
3. Name it (e.g., "AI Software House")
4. Copy the key and add to `.env` as `ANTHROPIC_API_KEY`
5. Ensure you have credits in your Anthropic account

#### GitHub Personal Access Token

1. Go to [GitHub Settings > Developer settings > Personal access tokens > Tokens (classic)](https://github.com/settings/tokens)
2. Click "Generate new token (classic)"
3. Name it (e.g., "AI Software House")
4. Select the following scopes:
   - ✅ `repo` (all sub-scopes) - Full repository access
   - ✅ `workflow` - Update GitHub Actions workflows
   - ✅ `project` - Access GitHub Projects
   - ✅ `write:packages` - Upload packages to GitHub Package Registry
5. Click "Generate token"
6. Copy the token and add to `.env` as `GITHUB_TOKEN`
7. ⚠️ **Save this token securely** - you won't be able to see it again!

### 5. Run the Application

```bash
# Interactive mode - talk to your PM
python -m src.main start

# Or use direct commands
python -m src.main plan --requirements "Build a todo app with React"
python -m src.main implement --repo my-project --description "Add user authentication"
python -m src.main config  # Check configuration status
```

## 📖 How to Use

### Starting a New Project

1. Run `python -m src.main start`
2. Choose option 1: "Start a new project"
3. Describe your project requirements in detail
4. Type `END` on a new line when finished
5. Your PM will:
   - Analyze requirements
   - Break them into tasks
   - Create GitHub issues
   - Set up a project board
   - Provide a project plan

### Implementing Features

1. From the main menu, choose "Implement a feature"
2. Provide:
   - Repository name
   - Feature description
   - Acceptance criteria
   - (Optional) Task card URL
3. Your mid-level developer will:
   - Create a feature branch
   - Implement the feature
   - Create a pull request
   - Link it to the task card

### Code Review Workflow

1. After implementation, choose "Review a pull request"
2. Provide repository name and PR number
3. Your senior developer will:
   - Review the code thoroughly
   - Check for quality, security, performance
   - Approve or request changes
   - Provide constructive feedback

### Testing Features

1. Choose "Test a feature"
2. Provide:
   - Repository name
   - Branch name
   - PR number
   - Feature description
   - Acceptance criteria
3. Your QA tester will:
   - Set up the environment
   - Test all scenarios
   - Perform browser testing (if web app)
   - Report any bugs
   - Recommend merge or fixes

## 🏗️ Project Structure

```
melina_krzemowa/
├── config/
│   ├── agents.yaml          # Agent configurations
│   └── tasks.yaml           # Task templates
├── src/
│   ├── agents/              # Agent definitions
│   │   ├── pm_agent.py
│   │   ├── mid_developer_agent.py
│   │   ├── senior_developer_agent.py
│   │   └── tester_agent.py
│   ├── tools/               # Tools for agents
│   │   ├── github_tools.py  # GitHub integration
│   │   ├── code_execution_tools.py
│   │   └── browser_testing_tools.py
│   ├── config.py            # Configuration management
│   ├── crew.py              # Crew orchestration
│   └── main.py              # CLI interface
├── workspace/               # Working directory (created automatically)
├── env.template             # Environment template
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## 🔧 Advanced Configuration

### Temperature Settings

Control how creative vs deterministic each agent is (0.0 = deterministic, 1.0 = creative):

```env
MID_DEVELOPER_TEMPERATURE=0.7    # Slightly creative for implementation
SENIOR_DEVELOPER_TEMPERATURE=0.5  # More focused for reviews
PM_TEMPERATURE=0.6               # Balanced for planning
TESTER_TEMPERATURE=0.7           # Creative for finding edge cases
```

### Browser Testing

```env
BROWSER_TYPE=chromium        # Options: chromium, firefox, webkit
BROWSER_HEADLESS=true        # Set to false to watch testing in real-time
```

### Docker Support (Coming Soon)

```env
USE_DOCKER=false             # Set to true for isolated code execution
```

### Verbose Logging

```env
VERBOSE=true                 # Set to false for less detailed output
```

## 🎯 Workflow Example

Here's a complete workflow from requirements to deployed feature:

1. **Start**: `python -m src.main start`

2. **New Project**:

   ```
   Requirements: Build a todo app with user authentication,
   task management, and export to CSV functionality.
   ```

3. **PM Creates Plan**:

   - Creates GitHub repository
   - Sets up project board
   - Creates issues for each feature
   - Prioritizes work

4. **Feature Implementation**:

   - Mid-dev implements user authentication
   - Creates feature branch: `feature/1-user-authentication`
   - Commits code with clear messages
   - Opens PR #1

5. **Code Review**:

   - Senior dev reviews PR #1
   - Checks code quality, security
   - Requests changes: "Add password hashing"

6. **Fix Issues**:

   - Mid-dev addresses feedback
   - Adds bcrypt password hashing
   - Updates PR with new commits
   - Responds to review comments

7. **Re-review**:

   - Senior dev approves PR #1

8. **Testing**:

   - QA tester checks out branch
   - Tests login/logout flows
   - Tests edge cases
   - Verifies in browser
   - Takes screenshots
   - Approves for merge

9. **Merge**:

   - Senior dev merges PR #1
   - Deletes feature branch
   - Updates task card to "Done"

10. **Repeat** for next features!

## 🤝 Team Interaction

### When the PM Asks Questions

Your PM will only ask questions for:

- Critical blockers
- Ambiguous requirements that could lead to wasted work
- Security/privacy decisions
- Budget/timeline constraints

For everything else, the team makes informed decisions and documents assumptions.

### Providing Feedback

You can:

- Review PRs yourself alongside the senior dev
- Test features manually
- Provide feedback through GitHub comments
- Ask the PM to adjust priorities
- Request changes to implementation approach

## 📊 Model Cost Optimization

The system is designed to optimize costs:

- **Mid-developer** uses cheaper models (gpt-4o-mini or claude-haiku) for routine coding
- **Senior developer** uses premium models (gpt-4o or claude-sonnet) only for reviews and complex tasks
- **PM** uses premium models for planning but not for routine updates
- **Tester** uses cheaper models for most testing tasks

Estimated cost for typical feature (rough estimates):

- Feature implementation: $0.10-0.50
- Code review: $0.05-0.15
- Testing: $0.05-0.20
- **Total per feature**: ~$0.20-0.85

## 🐛 Troubleshooting

### "Configuration validation failed"

- Check that all required API keys are set in `.env`
- Ensure `GITHUB_TOKEN` and `GITHUB_OWNER` are configured
- Verify API keys are valid and have credits

### GitHub API errors

- Check token permissions (needs `repo`, `workflow`, `project` scopes)
- Verify `GITHUB_OWNER` is correct (your username or org)
- Ensure repository exists or agent has permission to create it

### Browser testing fails

- Run `playwright install chromium` to install browsers
- Check that Node.js is installed
- Try setting `BROWSER_HEADLESS=false` to see what's happening

### "Module not found" errors

- Activate virtual environment: `source venv/bin/activate`
- Reinstall dependencies: `pip install -r requirements.txt`

## 🔐 Security Notes

- ⚠️ **Never commit `.env` file** - it contains sensitive keys
- 🔒 **Rotate API keys** periodically
- 🛡️ **Use repository secrets** for production deployments
- 👥 **Limit token permissions** to only what's needed
- 🚫 **Don't share your `.env` file** with anyone

## 🚧 Roadmap

Coming soon:

- [ ] Automated test generation
- [ ] CI/CD integration
- [ ] Slack/Discord notifications
- [ ] Multi-repository project support
- [ ] Docker-based code execution
- [ ] Performance benchmarking
- [ ] Cost tracking and reporting
- [ ] Team metrics and analytics
- [ ] Support for more programming languages
- [ ] Custom agent personalities

## 📝 License

This project is provided as-is for your use. Modify and extend as needed!

## 🙏 Credits

Built with:

- [CrewAI](https://www.crewai.com/) - Multi-agent orchestration
- [LangChain](https://www.langchain.com/) - LLM integration
- [PyGithub](https://github.com/PyGithub/PyGithub) - GitHub API
- [Playwright](https://playwright.dev/) - Browser testing
- [Rich](https://github.com/Textualize/rich) - Beautiful terminal output

---

**Happy Building! 🚀**

If you have questions or issues, check the troubleshooting section or review your configuration.
