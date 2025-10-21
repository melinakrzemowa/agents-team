# 🔄 PR Merging & State Persistence

Two critical features have been added to make your AI Software House production-ready!

## 🎯 Feature 1: Automatic PR Merging

### What's New

PRs are now **automatically merged** after passing review and tests!

### The Complete Workflow

```
1. Developer creates PR
   ↓
2. Senior Dev reviews
   ├─ Approved → Continue
   └─ Changes requested → Back to developer
   ↓
3. QA Tester tests
   ├─ Tests pass → Continue
   └─ Tests fail → Back to developer
   ↓
4. 🎉 AUTO-MERGE
   ├─ Squash merge with clean commit message
   ├─ Delete feature branch
   └─ Close related issue
```

### Merge Process Details

**What Happens During Merge:**

1. **Mergeability Check**

   ```
   ✓ Checks for merge conflicts
   ✓ Waits for GitHub to compute mergeability
   ✓ Retries if needed
   ```

2. **Merge Execution**

   ```
   Method: Squash merge (clean history)
   Title: feat: Feature Name (#PR_NUMBER)
   Message: Includes task details and "Autonomously developed"
   ```

3. **Cleanup**

   ```
   ✓ Deletes feature branch
   ✓ Closes related GitHub issue
   ✓ Adds comment to issue with PR link
   ```

4. **Notifications**
   ```
   🎉 Task #5 completed and merged!
   ✓ Successfully merged PR #12
   ✓ Deleted branch: feature/user-auth
   ✓ Closed issue #5
   ```

### Merge Failure Handling

If merge fails:

- **Merge conflicts** → Notification + retry later
- **GitHub API issues** → Retry with error handling
- **Permission issues** → Critical error notification
- **Max retries** → Task skipped, continues with others

### Example Output

```
[cyan]Merging PR #12: User Authentication...
[dim]Waiting for GitHub to compute mergeability...
[bold green]✓ Successfully merged PR #12
[dim]  Deleted branch: feature/user-auth
[dim]  Closed issue #5

[bold green]🎉 Task #5 completed and merged!
```

## 🛡️ Feature 2: Safe State Persistence

### What's New

Your autonomous mode is now **crash-proof** with:

- ✅ Auto-save every minute
- ✅ Graceful shutdown on Ctrl+C
- ✅ State restoration on restart
- ✅ No lost progress

### How It Works

**Automatic State Saving:**

1. **Auto-save (every 60 seconds)**

   ```
   While running:
   ├─ Saves all queue states
   ├─ Saves active tasks
   ├─ Saves completed tasks
   └─ Saves timestamps
   ```

2. **On Graceful Shutdown (Ctrl+C)**

   ```
   User presses Ctrl+C
   ├─ Save current state
   ├─ Wait for workers to finish current tasks (10s timeout)
   ├─ Stop all threads
   └─ Confirm state saved
   ```

3. **On Restart**
   ```
   Autonomous mode starts
   ├─ Check for saved state file
   ├─ Restore all queues
   ├─ Restore completed tasks
   └─ Continue where you left off
   ```

### What Gets Saved

```json
{
  "project_name": "My Project",
  "repo_name": "my-repo",
  "timestamp": "2025-10-21T15:45:30",
  "pending_tasks": [
    {"id": 5, "title": "User Auth", ...}
  ],
  "implementation_tasks": [
    {"id": 7, "title": "Dashboard", ...}
  ],
  "review_items": [
    {"pr_number": 12, "task": {...}}
  ],
  "test_items": [
    {"pr_number": 13, "task": {...}}
  ],
  "active_tasks": {
    "mid-dev-1": {"status": "implementing", ...}
  },
  "completed_tasks": [
    {"id": 3, "title": "Login Page", ...}
  ]
}
```

### State File Location

```
./workspace/.state/autonomous_<project_name>.json
```

Each project has its own state file!

### Graceful Shutdown Process

**When you press Ctrl+C:**

```
1. User presses Ctrl+C
   ↓
2. [yellow]⚠ Graceful shutdown initiated...
   ↓
3. [cyan]💾 Saving current state...
   [dim]State saved: 3 pending, 1 in progress, 5 completed
   ↓
4. [cyan]Stopping worker threads...
   [dim]Waiting for worker 1/5...
   [dim]Waiting for worker 2/5...
   ...
   ↓
5. [green]✓ Shutdown complete. State saved.
   [dim]You can safely restart - progress will be restored.
```

**Workers finish their current operations:**

- Up to 10 seconds per worker
- Current task completes if possible
- State always saved before exit

### State Restoration

**When you restart:**

```
[bold cyan]🚀 Starting Autonomous Software House...

[green]Found saved state from: 2025-10-21T15:45:30
[dim]  3 pending tasks
  1 in progress
  5 completed

[green]✓ Restored previous session state

[cyan]Starting workers...
```

**What Resumes:**

- ✅ Pending tasks in queue
- ✅ Tasks in implementation
- ✅ PRs waiting for review
- ✅ Features waiting for testing
- ✅ Completed task count

**What Doesn't Resume:**

- ❌ Active task mid-execution (will restart)
- ❌ Open connections/sessions
- ❌ Temporary API states

## 🎮 Usage

### Starting Autonomous Mode

```bash
python -m src.main start
# Choose option 8: Autonomous Mode
```

**You'll see:**

```
🛡️ Safe Shutdown:
  - Press Ctrl+C to stop gracefully
  - State is auto-saved every minute
  - Progress is preserved across restarts
  - Active tasks will complete before shutdown
```

### Safe Stopping

**Just press `Ctrl+C`!**

The system will:

1. Save state
2. Finish current tasks
3. Stop cleanly
4. Confirm everything saved

### Resuming Work

**Just start autonomous mode again!**

The system will:

1. Check for saved state
2. Restore everything
3. Continue from where you left off

No special commands needed!

## 📊 Examples

### Example 1: Normal Workflow

```
Developer creates PR #15
  ↓
Senior Dev reviews PR #15
  ✓ Approved
  ↓
Tester tests PR #15
  ✓ Tests passed
  ↓
[cyan]Merging PR #15: Shopping Cart...
[bold green]✓ Successfully merged PR #15
  [dim]Deleted branch: feature/shopping-cart
  [dim]Closed issue #8

[bold green]🎉 Task #8 completed and merged!
```

### Example 2: With Changes Requested

```
Developer creates PR #16
  ↓
Senior Dev reviews PR #16
  ❌ Changes requested
  [yellow]Sending back to developer...
  ↓
Developer fixes PR #16
  ↓
Senior Dev reviews PR #16
  ✓ Approved
  ↓
[continues to testing...]
```

### Example 3: Graceful Shutdown

```
[User presses Ctrl+C]

[yellow]⚠ Graceful shutdown initiated...
[cyan]💾 Saving current state...
[dim]  State saved: 5 pending, 2 in progress, 12 completed

[cyan]Stopping worker threads...
[dim]  Waiting for worker 1/5...
[dim]  Waiting for worker 2/5...
[dim]  Waiting for worker 3/5...
[dim]  Waiting for worker 4/5...
[dim]  Waiting for worker 5/5...

[green]✓ Shutdown complete. State saved.
[dim]You can safely restart - progress will be restored.
```

### Example 4: Restoration

```
python -m src.main start
[Choose option 8]

[bold cyan]🚀 Starting Autonomous Software House...

[green]Found saved state from: 2025-10-21T16:30:15
[dim]  5 pending tasks
  2 in progress
  12 completed

[green]✓ Restored previous session state

[cyan]Starting workers...

Team Status
┏━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━┓
┃ Agent         ┃ Status        ┃ Current Task     ┃ Duration ┃
┡━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━┩
│ mid-dev-1     │ implementing  │ Dashboard        │ 5s       │
│ mid-dev-2     │ idle          │ -                │ -        │
│ senior-rev... │ reviewing     │ PR #17           │ 12s      │
│ tester        │ idle          │ -                │ -        │
└───────────────┴───────────────┴──────────────────┴──────────┘

[Team continues working!]
```

## 🎯 Benefits

### For PR Merging

✅ **Fully Automated**

- No manual intervention needed
- Complete CI/CD pipeline
- Clean git history

✅ **Safe**

- Checks mergeability
- Handles conflicts
- Retries on failure

✅ **Clean**

- Squash commits
- Deletes branches
- Closes issues

✅ **Traceable**

- Clear commit messages
- Links to PRs and issues
- Autonomous tag

### For State Persistence

✅ **Crash-Proof**

- Never lose progress
- Auto-save every minute
- Graceful shutdown

✅ **Resumable**

- Pick up where you left off
- No configuration needed
- Automatic restoration

✅ **Safe**

- Can stop anytime with Ctrl+C
- Workers finish current tasks
- State always saved

✅ **Transparent**

- See what's saved
- Know what will resume
- Clear status messages

## 🔧 Configuration

### Merge Method

Currently uses **squash merge**. To change:

```python
# In src/autonomous_crew.py, _merge_pr()
merge_result = pr.merge(
    merge_method='squash',  # Options: 'merge', 'squash', 'rebase'
    ...
)
```

### Auto-Save Interval

Currently saves every **60 seconds**. To change:

```python
# In src/autonomous_crew.py, _run_with_live_display()
if time.time() - last_save >= 60:  # Change 60 to your preference
    self._save_state()
```

### Worker Timeout

Currently waits **10 seconds** per worker on shutdown. To change:

```python
# In src/autonomous_crew.py, stop()
worker.join(timeout=10)  # Change 10 to your preference
```

## ⚠️ Important Notes

### State Files

- One state file per project
- Stored in `./workspace/.state/`
- Not committed to git (in `.gitignore`)
- Can be deleted to start fresh

### Shutdown Timing

- Workers get 10 seconds to finish
- If timeout: worker is forcefully stopped
- State is saved regardless
- May lose in-progress work if timeout

### Manual Cleanup

If you want to start completely fresh:

```bash
# Delete state file
rm workspace/.state/autonomous_<project_name>.json

# Or delete all state files
rm workspace/.state/autonomous_*.json
```

### Network Issues

- State saves locally (always works)
- GitHub operations may fail on restore
- Errors are handled gracefully
- Work continues with other tasks

## 🎉 What This Means

### You Can Now:

✅ Run autonomous mode overnight
✅ Stop and restart anytime without losing progress
✅ Let the team merge PRs automatically
✅ Focus on strategy while team handles execution
✅ Trust the system to save state
✅ Close your laptop without worry

### The Team Can Now:

✅ Complete entire features end-to-end
✅ Merge approved and tested code automatically
✅ Clean up after themselves (branches, issues)
✅ Survive crashes and restarts
✅ Continue multi-day projects
✅ Work truly autonomously

## 🚀 Try It Now!

```bash
# Start autonomous mode
python -m src.main start
# Choose option 8

# Let it run for a bit...
# Press Ctrl+C

# Start again
python -m src.main start
# Choose option 8
# Watch it resume!
```

---

**Your AI team is now production-ready!** 🎯

They can merge their own PRs and never lose progress, even if you close the app or your computer crashes.
