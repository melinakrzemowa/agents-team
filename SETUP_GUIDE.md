# 🔧 Detailed Setup Guide

This guide walks you through every step needed to get your AI Software House up and running.

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Installing Python Dependencies](#installing-python-dependencies)
3. [Getting API Keys](#getting-api-keys)
4. [Configuring GitHub Access](#configuring-github-access)
5. [Setting Up Your Environment](#setting-up-your-environment)
6. [Testing Your Setup](#testing-your-setup)
7. [First Run](#first-run)

---

## Prerequisites

### Required Software

1. **Python 3.9 or higher**

   ```bash
   # Check your Python version
   python3 --version

   # If not installed, download from https://www.python.org/downloads/
   ```

2. **Git**

   ```bash
   # Check if Git is installed
   git --version

   # If not installed:
   # macOS: Install Xcode Command Line Tools
   xcode-select --install

   # Ubuntu/Debian
   sudo apt-get install git

   # Windows: Download from https://git-scm.com/downloads
   ```

3. **Node.js 16+ (for browser testing)**

   ```bash
   # Check Node version
   node --version

   # If not installed, download from https://nodejs.org/
   # Or use nvm (recommended):
   curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.0/install.sh | bash
   nvm install 20
   nvm use 20
   ```

---

## Installing Python Dependencies

### Step 1: Create Virtual Environment

```bash
# Navigate to project directory
cd melina_krzemowa

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate

# You should see (venv) in your terminal prompt
```

### Step 2: Install Python Packages

```bash
# Upgrade pip
pip install --upgrade pip

# Install all requirements
pip install -r requirements.txt

# This will take a few minutes
```

### Step 3: Install Playwright Browsers

```bash
# Install browser binaries for testing
playwright install chromium

# Optional: Install other browsers
playwright install firefox
playwright install webkit
```

---

## Getting API Keys

### OpenAI API Key

**You'll need this if you want to use GPT models (recommended).**

1. **Create OpenAI Account**

   - Go to [platform.openai.com](https://platform.openai.com/)
   - Sign up or log in

2. **Add Payment Method**

   - Go to [Billing Settings](https://platform.openai.com/account/billing/overview)
   - Add a payment method
   - Add credits (start with $10-20)

3. **Create API Key**

   - Go to [API Keys](https://platform.openai.com/api-keys)
   - Click "Create new secret key"
   - Name: "AI Software House"
   - Click "Create secret key"
   - **Copy the key immediately** (you won't see it again!)
   - Save it securely

4. **Recommended Models**
   - `gpt-4o-mini` - Fast and cost-effective ($0.15/1M input tokens)
   - `gpt-4o` - Best quality ($2.50/1M input tokens)
   - `gpt-4-turbo` - Good balance ($10/1M input tokens)

### Anthropic API Key

**You'll need this if you want to use Claude models.**

1. **Create Anthropic Account**

   - Go to [console.anthropic.com](https://console.anthropic.com/)
   - Sign up or log in

2. **Add Payment Method**

   - Go to [Billing](https://console.anthropic.com/settings/billing)
   - Add payment method
   - Add credits (start with $10-20)

3. **Create API Key**

   - Go to [API Keys](https://console.anthropic.com/settings/keys)
   - Click "Create Key"
   - Name: "AI Software House"
   - Click "Create"
   - **Copy the key immediately**
   - Save it securely

4. **Recommended Models**
   - `claude-3-haiku-20240307` - Fast and cheap ($0.25/1M input tokens)
   - `claude-3-5-sonnet-20241022` - Best quality ($3/1M input tokens)
   - `claude-3-opus-20240229` - Maximum capability ($15/1M input tokens)

---

## Configuring GitHub Access

### Step 1: Create Personal Access Token

1. **Go to GitHub Settings**

   - Click your profile picture (top right)
   - Settings → Developer settings → Personal access tokens → Tokens (classic)
   - Or go directly to: [github.com/settings/tokens](https://github.com/settings/tokens)

2. **Generate New Token**

   - Click "Generate new token (classic)"
   - Note: "AI Software House Token"
   - Expiration: Choose your preference (90 days recommended)

3. **Select Scopes**
   Select these permissions:

   ```
   ✅ repo
      ✅ repo:status
      ✅ repo_deployment
      ✅ public_repo
      ✅ repo:invite
      ✅ security_events

   ✅ workflow

   ✅ write:packages
      ✅ read:packages

   ✅ admin:org (only if using an organization)
      ✅ read:org
      ✅ write:org

   ✅ project
      ✅ read:project
   ```

4. **Generate and Save**
   - Click "Generate token"
   - **Copy the token immediately** (starts with `ghp_`)
   - Save it securely - you won't see it again!

### Step 2: Enable GitHub Projects (if needed)

1. Go to your GitHub profile/organization
2. Click "Projects" tab
3. If you don't see it, enable it in Settings

---

## Setting Up Your Environment

### Step 1: Copy Template

```bash
# In your project directory
cp env.template .env
```

### Step 2: Edit .env File

Open `.env` in your favorite editor and fill in the values:

```bash
# Use your preferred editor
nano .env
# or
vim .env
# or
code .env  # VS Code
```

### Step 3: Configure Required Values

**Minimum required configuration:**

```env
# =============================================================================
# AI MODEL CONFIGURATION
# =============================================================================

# Add your OpenAI key
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# Model selection (these are good defaults)
MID_DEVELOPER_MODEL=gpt-4o-mini
SENIOR_DEVELOPER_MODEL=gpt-4o
PM_MODEL=gpt-4o
TESTER_MODEL=gpt-4o-mini

# =============================================================================
# GITHUB CONFIGURATION
# =============================================================================

# Add your GitHub token
GITHUB_TOKEN=ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# Add your GitHub username (not email!)
GITHUB_OWNER=your-github-username
```

### Step 4: (Optional) Configure Claude Models

If you want to use Claude instead of or alongside GPT:

```env
# Add Anthropic key
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# Switch models to Claude
MID_DEVELOPER_MODEL=claude-3-haiku-20240307
SENIOR_DEVELOPER_MODEL=claude-3-5-sonnet-20241022
PM_MODEL=claude-3-5-sonnet-20241022
TESTER_MODEL=claude-3-haiku-20240307

# Or mix and match!
# MID_DEVELOPER_MODEL=gpt-4o-mini
# SENIOR_DEVELOPER_MODEL=claude-3-5-sonnet-20241022
# PM_MODEL=gpt-4o
# TESTER_MODEL=claude-3-haiku-20240307
```

### Step 5: (Optional) Advanced Configuration

```env
# Temperature settings (0.0 = deterministic, 1.0 = creative)
MID_DEVELOPER_TEMPERATURE=0.7
SENIOR_DEVELOPER_TEMPERATURE=0.5
PM_TEMPERATURE=0.6
TESTER_TEMPERATURE=0.7

# Browser testing
BROWSER_TYPE=chromium
BROWSER_HEADLESS=true  # Set to false to watch testing

# System settings
WORK_DIR=./workspace
MAX_ITERATIONS=10
VERBOSE=true
```

---

## Testing Your Setup

### Step 1: Verify Configuration

```bash
# Make sure virtual environment is activated
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Check configuration
python -m src.main config
```

You should see:

```
✓ OpenAI API Key configured
✓ GitHub Token configured
✓ GitHub Owner: your-username

Model Configuration:
  PM: gpt-4o
  Senior Dev: gpt-4o
  Mid Dev: gpt-4o-mini
  Tester: gpt-4o-mini
```

### Step 2: Test API Connections

```bash
# Test by starting interactive mode
python -m src.main start
```

If everything is configured correctly, you'll see:

```
🏢 AI Software House

Welcome to your AI-powered software development team!
...
✓ Configuration validated successfully!
Initializing your development team...
✓ Team ready!
```

### Step 3: Common Issues

**"Configuration validation failed"**

- Check that all required variables are set in `.env`
- Ensure API keys don't have extra spaces or quotes
- Verify `GITHUB_OWNER` is your username, not email

**"Invalid authentication credentials"**

- Double-check your API key is copied correctly
- Ensure you have credits in your OpenAI/Anthropic account
- Try creating a new API key

**"GitHub token insufficient permissions"**

- Verify you selected all required scopes when creating the token
- Create a new token with the correct permissions

---

## First Run

### Quick Test Project

Let's create a simple test project to verify everything works:

```bash
# Start interactive mode
python -m src.main start

# Choose option 1: Start a new project

# Enter requirements (then type END):
Create a simple Python calculator that can add, subtract, multiply, and divide two numbers.
It should have a command-line interface.
END

# Your PM will analyze and create a project plan
```

### What Should Happen

1. **PM analyzes requirements** (takes 10-30 seconds)
2. **Creates tasks** (you'll see the agent thinking)
3. **Outputs project plan** with:
   - GitHub repository details
   - Task breakdown
   - Initial sprint plan

### Next Steps

After the plan is created:

- Check your GitHub account - you should see new repository and issues
- Try implementing a feature
- Practice the code review workflow
- Test the browser testing features

---

## Cost Monitoring

### Tracking Usage

**OpenAI:**

- View usage at [platform.openai.com/usage](https://platform.openai.com/usage)
- Set up billing alerts in settings

**Anthropic:**

- View usage at [console.anthropic.com/settings/billing](https://console.anthropic.com/settings/billing)

### Estimated Costs

For a typical small project (5-10 features):

- **Planning**: $0.50-2.00
- **Implementation** (5 features): $0.50-2.50
- **Code reviews** (5 PRs): $0.25-0.75
- **Testing** (5 features): $0.25-1.00
- **Total**: ~$1.50-6.25

Using cheaper models can reduce costs by 60-80%.

---

## Need Help?

### Verification Checklist

Before asking for help, verify:

- [ ] Python 3.9+ installed
- [ ] Virtual environment activated
- [ ] All requirements installed
- [ ] `.env` file created and filled
- [ ] API keys are valid and have credits
- [ ] GitHub token has correct permissions
- [ ] `GITHUB_OWNER` is set to your username
- [ ] `python -m src.main config` shows all checkmarks

### Common Commands

```bash
# Check Python version
python3 --version

# Activate virtual environment
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Check configuration
python -m src.main config

# Test with a simple command
python -m src.main plan --requirements "Build a hello world app"
```

### Getting More Help

1. Check the main [README.md](README.md) troubleshooting section
2. Review error messages carefully
3. Verify API keys at provider dashboards
4. Check GitHub token permissions

---

**You're all set! Time to build something amazing with your AI team! 🚀**
