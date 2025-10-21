# ⚡ Quick Start: Autonomous Mode

Get your AI team working autonomously in 5 minutes!

## 🎯 What You'll Get

A fully autonomous AI software house that:

- Loads tasks from GitHub automatically
- Works on multiple features in parallel
- Reviews, tests, and merges automatically
- Runs until all tasks are complete

## 🚀 5-Minute Setup

### Already Have a Project?

```bash
python -m src.main start
# Choose option 8: 🚀 Start Autonomous Mode
# Confirm: Yes
# Watch your team work!
```

### Starting Fresh?

```bash
python -m src.main start
```

**Step 1:** Choose option 1 (Start new project)

**Step 2:** Enter your requirements:

```
Build a task management API with:
- User authentication (JWT)
- Create/read/update/delete tasks
- Task categories
- Due dates and priorities
- RESTful endpoints
END
```

**Step 3:** Wait for PM to create issues (~1 minute)

**Step 4:** Choose option 8 (Start Autonomous Mode)

**Step 5:** Sit back and watch! ☕

## 📊 What You'll See

### Live Dashboard

```
╭────────────────────────────────────────────╮
│    🏢 Autonomous Software House            │
│         Task Management API                │
╰────────────────────────────────────────────╯

Team Status
┏━━━━━━━━━━━━━┳━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━┳━━━━━━━━━┓
┃ Agent       ┃ Status      ┃ Current Task    ┃ Time    ┃
┡━━━━━━━━━━━━━╇━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━╇━━━━━━━━━┩
│ mid-dev-1   │ implementing│ JWT Auth        │ 120s    │
│ mid-dev-2   │ implementing│ Task CRUD       │ 45s     │
│ senior-dev  │ reviewing   │ PR #3           │ 30s     │
│ tester      │ idle        │ -               │ -       │
│             │             │                 │         │
│ Pending     │ 3 tasks     │                 │         │
│ In Review   │ 1 PR        │                 │         │
│ Testing     │ 0 features  │                 │         │
│ Completed   │ 2 tasks ✓   │                 │         │
└─────────────┴─────────────┴─────────────────┴─────────┘
```

## 🛑 Stopping

Press `Ctrl+C` anytime to stop and return to menu.

Your progress is saved - just resume later!

## 💡 Quick Tips

### 1. Use Good Issue Labels

When PM creates issues, they'll have labels. You can add more on GitHub:

- `critical` or `blocker` = Done first
- `high-priority` = Done next
- `low-priority` = Done last

### 2. Monitor on GitHub

Open your repository while autonomous mode runs:

- Watch PRs being created
- See code reviews in real-time
- Check merged features

### 3. Let It Run

Autonomous mode works best when:

- You let it run for at least 30 minutes
- You don't stop/start frequently
- You check progress periodically

### 4. Perfect for Overnight

Start it before bed:

```bash
python -m src.main start
# Choose option 8
# Leave it running
# Wake up to completed features!
```

## 🎯 Example Projects

### Quick POC (30 mins)

```
Build a simple blog with:
- Post creation
- Markdown support
- Basic authentication
END
```

### Small API (2-3 hours)

```
Build a REST API for a todo app with:
- User registration and login
- CRUD operations for todos
- Categories and tags
- Search functionality
END
```

### MVP (4-8 hours)

```
Build an e-commerce platform with:
- Product catalog
- Shopping cart
- Checkout process
- Order management
- Basic admin panel
END
```

## ⚙️ Configuration

### Number of Parallel Developers

By default: 2 developers work in parallel

To change: Edit `src/autonomous_crew.py`:

```python
# Line ~147
for i in range(2):  # ← Change to 1, 2, 3, or more
    dev_worker = threading.Thread(...)
```

### Model Selection

Your autonomous team uses:

- PM: `gpt-5` (planning and coordination)
- Senior Dev: `gpt-5` (code review)
- Mid Devs: `gpt-4o-mini` (implementation)
- Tester: `gpt-4o-mini` (testing)

Configured in your `.env` file!

## 📈 Performance

### Speed

- Simple feature: 2-5 minutes
- Medium feature: 5-15 minutes
- Complex feature: 15-30 minutes
- Full MVP: 2-8 hours

(With 2 parallel developers)

### Cost

With default config (GPT-5 + GPT-4o-mini):

- Simple feature: ~$0.30-0.80
- Medium feature: ~$0.80-2.00
- Complex feature: ~$2.00-5.00
- Full MVP: ~$10-40

## 🎉 What Gets Done Automatically

### ✅ Development

- Feature branches created
- Code implemented
- Tests written
- Documentation added
- Commits with good messages

### ✅ Code Review

- Quality checks
- Best practices review
- Security review
- Performance review
- Constructive feedback

### ✅ Testing

- Automated tests run
- Manual testing performed
- Edge cases verified
- Bug reports created if needed

### ✅ Integration

- PRs merged to main
- Branches cleaned up
- Issues closed
- Project board updated

## 🚨 Current Limitations

1. **Simple tasks work best** - Complex architectural decisions may need guidance
2. **No deployment** - Merges code but doesn't deploy
3. **Can't interrupt mid-task** - Must wait for current task or stop completely
4. **Basic error recovery** - Complex errors may need manual intervention

## 🔮 Coming Soon

- [ ] Mid-run PM communication
- [ ] Deployment automation
- [ ] Smarter task prioritization
- [ ] Learning from feedback
- [ ] Slack/Discord integration
- [ ] Cost optimization mode

## 📚 Full Documentation

For complete details, see:

- **AUTONOMOUS_MODE.md** - Full documentation
- **README.md** - Complete system overview
- **PROJECT_STRUCTURE.md** - Code organization

---

## 🎯 Ready? Let's Go!

```bash
python -m src.main start
# Choose option 8: 🚀 Start Autonomous Mode
```

**Watch your AI team build software while you focus on other things!** ⚡

---

**Pro Tip:** Start with a small project (3-5 features) to learn how it works, then tackle bigger projects!
