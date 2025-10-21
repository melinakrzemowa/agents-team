# 🎯 Next Steps - What You Need To Do

Your AI Software House is now set up! Here's exactly what you need to do to start using it.

## ✅ Immediate Actions Required

### 1. Install Dependencies

```bash
cd /Users/bartoszkalinowski/Projects/melina_krzemowa

# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate

# Install requirements
pip install -r requirements.txt

# Install Playwright for browser testing
playwright install chromium
```

### 2. Get Your API Keys

You need **at least one** AI provider:

#### Option A: OpenAI (Recommended for GPT-4/5)

1. Go to https://platform.openai.com/api-keys
2. Create account or sign in
3. Add payment method and credits ($10-20 to start)
4. Click "Create new secret key"
5. Copy the key (starts with `sk-proj-` or `sk-`)
6. Save it - you'll add to `.env` next

#### Option B: Anthropic (For Claude models)

1. Go to https://console.anthropic.com/settings/keys
2. Create account or sign in
3. Add payment method and credits ($10-20 to start)
4. Click "Create Key"
5. Copy the key (starts with `sk-ant-`)
6. Save it - you'll add to `.env` next

#### Option C: Both (Mix and match models!)

Get both keys and you can use different models for different agents.

### 3. Get GitHub Personal Access Token

1. Go to https://github.com/settings/tokens
2. Click "Generate new token (classic)"
3. Name it: "AI Software House"
4. Select these scopes:
   - ✅ **repo** (all sub-items)
   - ✅ **workflow**
   - ✅ **write:packages**
   - ✅ **project**
5. Click "Generate token"
6. Copy the token (starts with `ghp_`)
7. **Save it immediately** - you won't see it again!

### 4. Configure Your Environment

The `.env` file already exists in your project. Edit it:

```bash
# Open in your favorite editor
nano .env
# or
code .env
# or
vim .env
```

**Fill in these required fields:**

```env
# Add your OpenAI key (if using GPT models)
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxx

# OR add your Anthropic key (if using Claude models)
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxx

# Add your GitHub token (required)
GITHUB_TOKEN=ghp_xxxxxxxxxxxxx

# Add your GitHub username (required)
GITHUB_OWNER=your-github-username
```

**Save the file!**

### 5. Test Your Configuration

```bash
# Make sure virtual environment is activated
source venv/bin/activate

# Test configuration
python -m src.main config
```

You should see:

```
✓ OpenAI API Key configured (or Anthropic)
✓ GitHub Token configured
✓ GitHub Owner: your-username
```

If you see errors, double-check your keys in `.env`.

### 6. Verify GitHub Connection (Optional but Recommended)

```bash
python scripts/setup_github.py
```

This will:

- Test your GitHub token
- Show your repositories
- Offer to create a test repository

### 7. Start Your First Project!

```bash
python -m src.main start
```

Or use the convenience script:

```bash
./run.sh
```

---

## 🎓 Suggested First Project

Try this simple project to learn the workflow:

**Project Idea:** Simple Calculator Web App

```
When prompted, enter:

Build a web-based calculator using Python Flask.
The calculator should:
- Support basic operations (add, subtract, multiply, divide)
- Have a clean web interface
- Handle division by zero errors
- Store calculation history in a JSON file
- Have a clear history button

Use HTML/CSS for the frontend, keep it simple and functional.

END
```

This project is:

- ✅ Small enough to complete quickly
- ✅ Complex enough to show the full workflow
- ✅ Great for testing all agents
- ✅ Easy to test in browser

---

## 📋 Understanding the Workflow

Once you start a project:

1. **You** describe requirements to the PM
2. **PM** creates plan, GitHub project, and task cards
3. **Mid Developer** implements features in branches
4. **Senior Developer** reviews pull requests
5. **Mid Developer** fixes any issues from review
6. **QA Tester** tests the feature thoroughly
7. **Senior Developer** merges approved PRs
8. **Repeat** for each feature!

You can:

- Review PRs yourself on GitHub
- Test features manually
- Provide feedback at any stage
- Adjust priorities through the PM

---

## 💡 Pro Tips

### Cost Optimization

Your current config uses:

- `gpt-4o-mini` for mid-developer (cheap)
- `gpt-4o` for senior developer (quality)
- `gpt-4o` for PM (quality)
- `gpt-4o-mini` for tester (cheap)

This is a **great balance** of cost and quality!

Expected costs:

- Small feature: $0.20-0.50
- Medium feature: $0.50-1.50
- Large feature: $1.50-3.00

### Model Selection

**Want to save more money?**

```env
# Use only cheap models
MID_DEVELOPER_MODEL=gpt-4o-mini
SENIOR_DEVELOPER_MODEL=gpt-4o-mini
PM_MODEL=gpt-4o-mini
TESTER_MODEL=gpt-4o-mini
```

**Want maximum quality?**

```env
# Use Claude Opus or GPT-4 for everything
SENIOR_DEVELOPER_MODEL=claude-3-5-sonnet-20241022
MID_DEVELOPER_MODEL=claude-3-5-sonnet-20241022
```

**Want to try Claude?**

```env
# Mix GPT and Claude
MID_DEVELOPER_MODEL=gpt-4o-mini
SENIOR_DEVELOPER_MODEL=claude-3-5-sonnet-20241022
PM_MODEL=claude-3-5-sonnet-20241022
TESTER_MODEL=gpt-4o-mini
```

### Watching Browser Tests

Want to see the browser testing in action?

```env
BROWSER_HEADLESS=false
```

Now when tests run, you'll see the browser window!

### Verbose Logging

Already enabled by default:

```env
VERBOSE=true
```

This shows you everything the agents are thinking and doing.

---

## 📚 Documentation Reference

- **README.md** - Full feature documentation
- **QUICKSTART.md** - 5-minute quick start
- **SETUP_GUIDE.md** - Detailed setup instructions
- **PROJECT_STRUCTURE.md** - How the code is organized
- **NEXT_STEPS.md** - This file!

---

## 🐛 Common Issues

**"Configuration validation failed"**

- Make sure `.env` has all required fields filled in
- Check for typos in variable names
- No quotes around values needed

**"Invalid API key"**

- Copy the key again carefully
- Check for extra spaces at start/end
- Verify you have credits in your account

**"GitHub authentication failed"**

- Verify token has correct scopes (repo, workflow, project)
- Check that token hasn't expired
- Make sure GITHUB_OWNER is your username, not email

**"Module not found"**

- Activate virtual environment: `source venv/bin/activate`
- Reinstall requirements: `pip install -r requirements.txt`

---

## 🎯 Your Checklist

Before starting your first project, verify:

- [ ] Python 3.9+ installed
- [ ] Virtual environment created and activated
- [ ] All requirements installed
- [ ] Playwright browsers installed
- [ ] OpenAI or Anthropic API key obtained
- [ ] GitHub Personal Access Token created
- [ ] `.env` file filled in with your keys
- [ ] `python -m src.main config` shows checkmarks
- [ ] GitHub connection verified (optional)

When all checked:

```bash
python -m src.main start
```

---

## 🚀 Ready to Launch!

You're all set! Your AI development team is ready to:

- Plan projects
- Write code
- Review pull requests
- Test features
- Deploy to GitHub

Start with a small project, learn the workflow, then tackle bigger challenges!

**Questions?** Check the documentation files or review error messages carefully - they're designed to be helpful!

---

**Welcome to your AI Software House! Let's build something amazing! 🎉**
