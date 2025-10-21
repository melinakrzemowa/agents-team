# ⚡ Quick Start Guide

Get your AI Software House running in 5 minutes!

## 1. Install Dependencies (2 minutes)

```bash
# Navigate to project
cd melina_krzemowa

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install requirements
pip install -r requirements.txt

# Install browser for testing
playwright install chromium
```

## 2. Configure Environment (2 minutes)

Edit the `.env` file and add your keys:

```env
# Required: At least one AI provider
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxx
# OR
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxx

# Required: GitHub access
GITHUB_TOKEN=ghp_xxxxxxxxxxxxx
GITHUB_OWNER=your-github-username
```

### Where to get keys:

- **OpenAI**: [platform.openai.com/api-keys](https://platform.openai.com/api-keys)
- **Anthropic**: [console.anthropic.com/settings/keys](https://console.anthropic.com/settings/keys)
- **GitHub Token**: [github.com/settings/tokens](https://github.com/settings/tokens) (need: repo, workflow, project scopes)

## 3. Test Your Setup (1 minute)

```bash
# Verify configuration
python -m src.main config

# Should show:
# ✓ OpenAI API Key configured
# ✓ GitHub Token configured
# ✓ GitHub Owner: your-username
```

## 4. Run Your First Project!

```bash
# Start interactive mode
python -m src.main start

# Choose: 1 (Start a new project)
# Enter your requirements
# Type END when done
```

## Example First Project

```
Requirements:
Create a simple todo list web application using Flask.
Users should be able to add, delete, and mark tasks as complete.
Store tasks in a JSON file for persistence.
END
```

Your PM will:

- ✅ Create a GitHub repository
- ✅ Break down into tasks
- ✅ Create GitHub issues
- ✅ Provide a project plan

Then you can:

- Have developers implement features
- Get code reviews from senior dev
- Run automated tests
- Deploy!

## 💡 Key Commands

```bash
# Interactive mode (recommended for beginners)
python -m src.main start

# Quick planning
python -m src.main plan --requirements "Build a calculator app"

# Implement feature
python -m src.main implement --repo my-repo --description "Add login page"

# Check config
python -m src.main config
```

## 🎯 Recommended Model Setup

**Optimized for cost:**

```env
MID_DEVELOPER_MODEL=gpt-4o-mini       # $0.15/1M tokens
SENIOR_DEVELOPER_MODEL=gpt-4o         # $2.50/1M tokens
PM_MODEL=gpt-4o
TESTER_MODEL=gpt-4o-mini
```

**Optimized for quality:**

```env
MID_DEVELOPER_MODEL=claude-3-5-sonnet-20241022
SENIOR_DEVELOPER_MODEL=claude-3-5-sonnet-20241022
PM_MODEL=claude-3-5-sonnet-20241022
TESTER_MODEL=claude-3-5-sonnet-20241022
```

**Optimized for balance (recommended):**

```env
MID_DEVELOPER_MODEL=gpt-4o-mini
SENIOR_DEVELOPER_MODEL=gpt-4o
PM_MODEL=gpt-4o
TESTER_MODEL=gpt-4o-mini
```

## 🐛 Quick Troubleshooting

**"Configuration validation failed"**

- Check `.env` file exists
- Verify all required fields are filled (no empty values)

**"Invalid API key"**

- Copy the key again (no extra spaces)
- Check you have credits in your account

**"GitHub authentication failed"**

- Verify token has correct scopes (repo, workflow, project)
- Make sure GITHUB_OWNER is your username, not email

## 📚 Next Steps

Once you're running:

1. **Read the full [README.md](README.md)** for detailed features
2. **Check [SETUP_GUIDE.md](SETUP_GUIDE.md)** for in-depth configuration
3. **Explore the workflow** - implement, review, test, merge
4. **Customize agents** in `config/agents.yaml`
5. **Add custom tools** in `src/tools/`

## 💰 Cost Estimate

Typical small project (5-10 features):

- With gpt-4o-mini/gpt-4o mix: **$2-5 total**
- With Claude Haiku/Sonnet mix: **$1-4 total**
- With all premium models: **$5-15 total**

Most features cost **$0.20-0.80 each** to fully implement and test.

## 🎉 You're Ready!

Your AI development team is ready to build amazing things. Start with a small project to get familiar with the workflow, then tackle bigger challenges!

```bash
python -m src.main start
```

**Happy building! 🚀**
