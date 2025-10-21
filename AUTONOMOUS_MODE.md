# 🚀 Autonomous Mode - Full AI Team Automation

Your AI Software House can now work completely autonomously! Agents coordinate, prioritize, and execute tasks automatically.

## 🎯 What is Autonomous Mode?

In autonomous mode, your AI team works like a real software house:

- **🤖 Fully Automated**: No manual intervention needed
- **⚡ Parallel Execution**: Multiple developers work simultaneously
- **🔄 Complete Workflow**: From implementation → review → testing → merge
- **🎯 Smart Prioritization**: PM assigns tasks based on priority labels
- **📊 Live Status**: Real-time dashboard showing what each agent is doing

## 🚀 How to Use

### Step 1: Start a Project

First, you need a project with GitHub issues:

```bash
python -m src.main start
# Choose option 1: Start new project
# Describe your requirements
# PM will create issues in GitHub
```

### Step 2: Start Autonomous Mode

```bash
# Still in the app:
# Choose option 8: 🚀 Start Autonomous Mode
```

### Step 3: Watch Your Team Work!

You'll see a live dashboard:

```
╭────────────────────────────────────────────────────────────╮
│         🏢 Autonomous Software House - My Project          │
╰────────────────────────────────────────────────────────────╯

Team Status
┏━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━┓
┃ Agent         ┃ Status        ┃ Current Task        ┃ Duration ┃
┡━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━┩
│ mid-dev-1     │ implementing  │ User Authentication │ 45s      │
│ mid-dev-2     │ implementing  │ Database Setup      │ 12s      │
│ senior-review │ idle          │ -                   │ -        │
│ tester        │ idle          │ -                   │ -        │
│               │               │                     │          │
│ Queues        │               │                     │          │
│   Pending     │ 5 tasks       │                     │          │
│   In Review   │ 0 PRs         │                     │          │
│   In Testing  │ 0 features    │                     │          │
│   Completed   │ 2 tasks       │                     │          │
└───────────────┴───────────────┴─────────────────────┴──────────┘
```

## 🎮 How It Works

### The Team

**👔 PM (Coordinator)**

- Monitors task queue
- Assigns work to developers based on priority
- Handles user interruptions
- Coordinates overall progress

**💻 Mid Developer 1 & 2 (Parallel Workers)**

- Take tasks from queue
- Implement features
- Create branches and PRs
- Fix issues from reviews
- Work simultaneously on different tasks

**🎯 Senior Developer (Reviewer)**

- Reviews all PRs
- Provides constructive feedback
- Approves or requests changes
- Ensures code quality

**🧪 QA Tester (Validator)**

- Tests approved features
- Runs automated tests
- Performs manual validation
- Reports bugs if found

### The Workflow

```
GitHub Issues
     ↓
Task Queue (Prioritized)
     ↓
[Dev 1] [Dev 2] ← Work in Parallel
     ↓
Pull Requests
     ↓
Senior Review
     ↓
If Changes Needed → Back to Devs
If Approved → Testing Queue
     ↓
QA Testing
     ↓
If Bugs Found → Back to Devs
If Passed → Auto-Merge!
     ↓
Completed ✓
```

### Priority System

Tasks are prioritized by GitHub labels:

- **🔴 critical** / **blocker**: Priority 100 (immediate)
- **🟠 high-priority**: Priority 80 (next)
- **🟢 low-priority**: Priority 20 (when time allows)
- **⚪ No label**: Priority 50 (normal)

## 📋 Task Assignment Logic

The PM automatically:

1. **Loads all open issues** from GitHub
2. **Calculates priority** based on labels
3. **Assigns to available developers**
4. **Monitors progress** of each agent
5. **Routes work** through review and testing
6. **Merges** when everything passes

## 🛑 Stopping Autonomous Mode

**Anytime**, press `Ctrl+C`:

```
^C
Stopping autonomous mode...
✓ Stopped
```

The work is saved and you can resume later!

## 💬 Communicating During Autonomous Mode

### Future Enhancement

You'll be able to send messages to the PM without stopping:

```python
# Type during autonomous mode:
> @pm What's the status?
> @pm Focus on authentication features first
> @pm Pause work on feature X
```

(Currently, you need to stop and resume to communicate)

## 🎯 Best Practices

### 1. Good Issue Descriptions

Make sure your GitHub issues have:

- **Clear title**: "Implement user authentication"
- **Detailed description**: What needs to be done
- **Acceptance criteria**: How to know it's done
- **Labels**: Priority and type (feature, bug, etc.)

### 2. Start Small

First time? Start with:

- 2-3 simple features
- Watch how the team works
- Learn the workflow

### 3. Use Labels Effectively

Label your issues:

```
critical, blocker    → Done first
high-priority        → Done next
feature, enhancement → Normal flow
low-priority         → Done last
```

### 4. Monitor Progress

Watch the live dashboard to:

- See what each agent is doing
- Track completed tasks
- Identify blockers
- Learn how your team works

### 5. Let It Run

Autonomous mode works best when:

- You let it run for extended periods
- You don't micromanage
- You trust the agents to self-coordinate
- You check in periodically

## 🔧 Advanced Configuration

### Adjust Worker Count

Edit `src/autonomous_crew.py`:

```python
# Change number of parallel developers
for i in range(2):  # ← Change this number
    dev_worker = threading.Thread(...)
```

### Customize Priority Calculation

Edit `_calculate_priority()` method to use:

- Issue creation date
- Number of comments
- Milestone assignment
- Custom label schemes

### Add More Agents

You can add:

- **DevOps agent** for deployment
- **Designer agent** for UI/UX
- **Documentation agent** for docs
- **Security agent** for audits

## 📊 Example Session

### Initial Setup

```bash
$ python -m src.main start

# Create project with 10 features
# PM creates 10 GitHub issues
```

### Start Autonomous Mode

```bash
# Choose option 8

🚀 Starting Autonomous Software House

Project: E-commerce Platform
Repository: ecommerce-platform

  📋 Loaded 10 tasks from GitHub

[Dashboard shows live progress]

# 30 minutes later...
# - Dev 1 completed 3 features
# - Dev 2 completed 3 features
# - 4 features in various stages
# - All reviews and tests passing

🎉 All tasks completed!
```

## 🎯 When to Use Autonomous Mode

**Perfect for:**

- ✅ Clear, well-defined tasks
- ✅ Standard features (CRUD, auth, etc.)
- ✅ POCs and MVPs
- ✅ Learning how AI teams work
- ✅ Running overnight/weekend work
- ✅ Projects with many small tasks

**Not ideal for:**

- ❌ Unclear requirements
- ❌ Experimental features
- ❌ When you need lots of input
- ❌ Complex architectural decisions
- ❌ First-time using the system

## 🚧 Current Limitations

1. **No mid-run communication** - Must stop to give new instructions
2. **Simple error recovery** - May need manual intervention for complex errors
3. **No deployment automation** - Merges to main but doesn't deploy
4. **Basic priority logic** - Just uses labels, not ML-based

## 🔮 Future Enhancements

Coming soon:

- [ ] Real-time PM messaging
- [ ] Deployment automation
- [ ] Smarter task prioritization
- [ ] Learning from past work
- [ ] Cost optimization
- [ ] Slack/Discord notifications
- [ ] Custom workflow rules
- [ ] Agent performance metrics

## 💡 Tips

1. **Start with planning first** - Let PM create issues
2. **Use good labels** - They control priority
3. **Write clear issues** - Better input = better output
4. **Monitor first few tasks** - Learn how it works
5. **Then let it run** - Trust the automation
6. **Check GitHub directly** - See PRs and progress
7. **Stop anytime** - No penalty, just resume later

## 🎉 Benefits

### Time Savings

- **Manual**: Hours of micro-management
- **Autonomous**: Minutes of setup, then hands-off

### Consistency

- Same workflow every time
- No steps skipped
- Complete documentation

### Scalability

- Works on 1 task or 100
- Parallel execution
- No coordination overhead

### Learning

- Watch how AI agents work
- Learn best practices
- See professional workflow

---

**Ready to let your AI team work autonomously? Try it now!** 🚀

```bash
python -m src.main start
# Choose option 8: 🚀 Start Autonomous Mode
```
