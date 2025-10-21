# 🔄 Resume Project Feature

Your AI Software House now has **state persistence**! You can resume projects after restarting the app.

## ✅ What's New

### Automatic Project Detection

When you start the app, it automatically detects if you have a project in progress:

```bash
python -m src.main start
```

You'll see:

```
📋 You have a project in progress!
  Project: My Calculator App
  Repository: calculator-app
  Last updated: 2025-10-21T15:30:00

Would you like to resume this project? (y/n):
```

### New Menu Options

The main menu now has:

- **Option 6**: View project history
- **Option 7**: Resume previous project

### Project State Tracking

The system automatically tracks:

- Current project name and repository
- Last update timestamp
- Project status
- Recent activity
- Planning notes

## 🎯 How to Use

### Method 1: Automatic Resume (Recommended)

1. Start the app:

   ```bash
   python -m src.main start
   ```

2. If you have a project in progress, you'll be prompted automatically

3. Say **yes** to resume, then give instructions:
   ```
   Continue with the next task
   END
   ```

### Method 2: Manual Resume

1. Start the app
2. Choose option **7** (Resume previous project)
3. Provide instructions for the PM

### Method 3: View History First

1. Choose option **6** (View project history)
2. See all your projects
3. Choose option **7** to resume the latest one

## 📝 Example Resume Instructions

When resuming, you can tell the PM:

**Continue working:**

```
Continue with the next feature on our list
END
```

**Check status:**

```
Check the repository status and tell me what's been completed
and what still needs work
END
```

**Review PRs:**

```
Review any open pull requests and coordinate the team to
get them merged
END
```

**Plan next phase:**

```
We completed phase 1. Now plan phase 2 with these new requirements:
- Add user authentication
- Add data export feature
END
```

**Check for issues:**

```
Check if there are any open issues or bugs that need attention
END
```

## 🔍 What the PM Will Do

When you resume, the PM will:

1. ✅ Look at the GitHub repository
2. ✅ Check existing issues and PRs
3. ✅ Review what's been completed
4. ✅ Understand the current state
5. ✅ Continue from where you left off

The PM has tools to:

- List repository files
- Read code
- Check issues
- Review PRs
- See project boards

## 📊 Project History

View all your projects:

```bash
python -m src.main start
# Choose option 6: View project history
```

You'll see:

```
Found 3 project(s):

1. Calculator App
   Repository: calculator-app
   Last Updated: 2025-10-21T15:30:00
   Status: In Progress

2. Todo List App
   Repository: todo-app
   Last Updated: 2025-10-20T14:20:00
   Status: Completed

3. Blog Platform
   Repository: blog-platform
   Last Updated: 2025-10-19T10:15:00
   Status: In Progress
```

## 💾 Where State is Stored

Project state is saved in:

```
workspace/.state/
  ├── current_project.json      # Active project
  ├── projects.json              # All projects history
  └── conversation_history.json  # Recent conversations
```

These files are automatically created and managed. They're in `.gitignore` so they won't be committed.

## 🎯 Best Practices

### When Starting a New Project

The system will now ask you to name your project:

```
What should we call this project? My Calculator App
Repository name? calculator-app
```

This helps track it for future resume.

### Before Closing the App

The state is automatically saved, so you can just exit normally. Your progress is preserved!

### Working on Multiple Projects

Each time you start a new project, it becomes the "current" project. The previous one is moved to history. To work on an old project:

1. View history (option 6)
2. Note the repository name
3. Resume and tell the PM which repo to work on

## 🆕 Enhanced Status Check

Option 5 (Check project status) now shows:

- Project name
- Repository
- Last updated time
- Current status
- GitHub link

## 🔄 Complete Workflow Example

### Day 1: Start Project

```bash
python -m src.main start
# Choose 1: Start new project
# Describe requirements
# System saves project state automatically
```

### Day 2: Resume

```bash
python -m src.main start
# Prompted: "You have a project in progress!"
# Choose: Yes
# Tell PM: "Continue with next feature"
# Work continues from where you left off
```

### Day 3: Check Status

```bash
python -m src.main start
# Choose 5: Check project status
# See current state
# Choose 7: Resume
# Continue working
```

## 🚀 Advanced Usage

### Resume with Specific Instructions

```
Check the repository my-calculator-app and:
1. Review all open PRs
2. Check if any issues need attention
3. Plan the next sprint based on remaining features
END
```

The PM will understand the context and continue appropriately!

### Multi-Day Projects

The state persists across:

- ✅ App restarts
- ✅ Computer restarts
- ✅ Days/weeks between sessions
- ✅ Multiple terminal sessions

Just restart the app and continue!

## 💡 Tips

1. **Name your projects clearly** - Makes it easier to identify in history
2. **Be specific when resuming** - Tell the PM exactly what you want
3. **Check status first** - Use option 5 to see current state
4. **Reference GitHub** - The PM can always check the repo for current state
5. **History is preserved** - Even completed projects stay in history

## 🔧 Technical Details

The state manager:

- Stores JSON files in `workspace/.state/`
- Keeps last 100 conversation messages
- Tracks up to unlimited projects (shows last 10 in history)
- Auto-saves after each major action
- Thread-safe and crash-resistant

## 🎉 Benefits

✅ **Never lose progress** - State persists between sessions
✅ **Pick up where you left off** - PM remembers context  
✅ **Work at your own pace** - Take breaks, come back anytime
✅ **Track multiple projects** - History of all your work
✅ **Seamless experience** - Automatic detection and prompts

---

**Now you can work on projects over multiple days without losing context!** 🚀
