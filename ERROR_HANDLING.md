# 🛡️ Error Handling & Visibility

Your AI Software House now has comprehensive error handling with visible notifications!

## 🎯 What's New

### 1. Visible Error Notifications

When errors occur, you'll see prominent notifications:

```
╭──────────────────── ERROR ────────────────────╮
│ 🚨 **Error in MID-DEV-1**                     │
│                                                │
│ **Context:** Implementing task #5: User Auth  │
│                                                │
│ **Error:** 404 Not Found - PR does not exist  │
│                                                │
│ **Recoverable:** Yes - will retry             │
│                                                │
│ **Time:** 2025-10-21T15:30:45                 │
╰────────────────────────────────────────────────╯

💡 Suggestions:
  • PR may not exist yet
  • Check if PR was created in repository
  • Verify PR number is correct
```

### 2. Live Error Dashboard

Errors appear in the live status display:

```
╭─────────────────────────────────────────────────╮
│ 🏢 Autonomous Software House  ⚠ 2 error(s)     │
╰─────────────────────────────────────────────────╯

Team Status
[... normal status ...]

Recent Errors
┏━━━━━━━━━┳━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┓
┃ Time    ┃ Agent     ┃ Error           ┃ Recoverable┃
┡━━━━━━━━━╇━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━┩
│ 15:30:45│ mid-dev-1 │ 404: PR not...  │ Yes        │
│ 15:31:12│ senior-dev│ 404: Repository.│ Yes        │
└─────────┴───────────┴─────────────────┴────────────┘
```

### 3. Smart Error Recovery

The system automatically:

- **Retries** failed operations (up to 3 times)
- **Skips** tasks that fail repeatedly
- **Creates repos** if they don't exist
- **Suggests fixes** for common problems
- **Stops** only for critical errors requiring manual intervention

## 🔧 Error Types & Handling

### 404 Errors (Not Found)

**Repository Not Found:**

```
❌ Error in PM
Context: Accessing repository my-project
Error: 404 Not Found

🤖 Auto-recovery: Attempting to create repository...
✓ Repository created successfully
```

**PR Not Found:**

```
❌ Error in SENIOR-DEV
Context: Reviewing PR #5
Error: 404 Not Found

💡 Suggestions:
  • PR may not exist yet
  • Developer may still be creating it

🔄 Action: Skipping to next task
```

### 403 Errors (Permission Denied)

**Critical - Requires Manual Fix:**

```
╭───────────────────────────────────────────────╮
│ 🚨 **Error in PM** - CRITICAL                 │
│                                                │
│ Context: Creating repository                  │
│ Error: 403 Forbidden - Permission denied      │
│ Recoverable: No - manual intervention needed  │
╰────────────────────────────────────────────────╯

🔒 Permission Error - Manual Fix Required

Your GitHub token is missing required permissions.

To fix:
  1. Go to: https://github.com/settings/tokens
  2. Create new token with these scopes:
     ☑️  repo (all)
     ☑️  workflow
     ☑️  write:packages
     ☑️  project
  3. Update GITHUB_TOKEN in .env
  4. Restart autonomous mode

See: FIX_GITHUB_TOKEN.md for detailed instructions
```

### Connection Errors

**Auto-retry:**

```
⚠ Connection timeout
🔄 Retrying (attempt 2/3)...
```

### Rate Limit Errors

**Auto-wait:**

```
⚠ GitHub rate limit reached
⏳ Waiting 60 seconds before continuing...
```

## 🔄 Automatic Recovery Actions

### 1. Retry Logic

Failed operations are retried automatically:

```python
Attempt 1: ❌ Failed
Attempt 2: ❌ Failed
Attempt 3: ✓ Success!
```

Each task gets 3 attempts before being skipped.

### 2. Repository Creation

If repository doesn't exist:

```
1. Detect 404 error
2. Attempt to create repository
3. If successful: Continue
4. If fails: Show error and stop
```

### 3. Task Skipping

After 3 failed attempts:

```
❌ Skipping task #5 after 3 failed attempts

Error logged for manual review
Team continues with other tasks
```

### 4. Graceful Degradation

```
Critical error → Stop and notify
Recoverable error → Retry
Network error → Wait and retry
Task error → Skip task, continue others
```

## 📊 Error Monitoring

### During Autonomous Mode

Errors show in:

1. **Live dashboard** - Recent errors table
2. **Console notifications** - Immediate pop-ups
3. **Error count** - In header
4. **Retry indicators** - On task status

### After Stopping

View error history:

```bash
# Errors are logged and can be reviewed
# Check console output for full error details
```

## 🎯 What Errors Mean

### Recoverable Errors (Continue Working)

✅ **404 - Not Found**

- PR doesn't exist yet
- Issue doesn't exist
- File not found
- **Action:** Retry or skip

✅ **Timeout**

- Network slow
- API slow
- **Action:** Retry with backoff

✅ **Rate Limit**

- Too many API calls
- **Action:** Wait and retry

✅ **Temporary Network**

- Connection interrupted
- **Action:** Retry

### Critical Errors (Need Manual Fix)

🚨 **403 - Permission Denied**

- Token missing permissions
- **Action:** Stop, fix token, restart

🚨 **401 - Unauthorized**

- Invalid token
- Token expired
- **Action:** Update token

🚨 **Repository Inaccessible**

- Private repo without access
- Deleted repo
- Wrong owner
- **Action:** Check configuration

## 💡 Best Practices

### 1. Monitor Error Dashboard

Watch the error table in live view:

- Spot patterns
- Identify systemic issues
- Know when to intervene

### 2. Let Retries Work

Don't stop immediately on first error:

- System retries automatically
- Most errors self-resolve
- Intervention needed only for critical errors

### 3. Fix Token Issues First

Before starting autonomous mode:

```bash
# Verify token has permissions
python scripts/setup_github.py
```

### 4. Check Repository Exists

Or let the system create it:

- System attempts auto-creation
- Falls back to error if creation fails

### 5. Read Error Messages

Errors include:

- What went wrong
- Why it happened
- How to fix it
- Whether it's recoverable

## 🔧 Configuration

### Error Retention

Errors are kept in memory:

- Last 100 errors stored
- Displayed on dashboard
- Cleared on restart

### Retry Settings

Current settings:

```python
Max retries per task: 3
Retry delay: 5 seconds
Timeout: Varies by operation
```

### Auto-Recovery

Enabled by default:

- Repository creation
- Task retries
- Error suggestions
- Graceful degradation

## 📝 Common Scenarios

### Scenario 1: PR Not Found

```
Error: 404 when reviewing PR #5

Why: Developer might still be creating it
Recovery: Skip for now, will appear in queue later
```

### Scenario 2: Repository Not Found

```
Error: 404 when accessing repository

Why: Repository doesn't exist yet
Recovery: System creates it automatically
Result: Work continues
```

### Scenario 3: Permission Error

```
Error: 403 when creating repository

Why: Token lacks 'repo' scope
Recovery: Manual - update token
Action: Stop, show fix instructions
```

### Scenario 4: Network Timeout

```
Error: Connection timeout

Why: Network issue or slow API
Recovery: Auto-retry 3 times
Result: Usually succeeds on retry
```

## 🎉 Benefits

### Visibility

✅ See errors immediately
✅ Understand impact
✅ Know if intervention needed
✅ Track error patterns

### Reliability

✅ Automatic retries
✅ Smart recovery
✅ Graceful degradation
✅ Work continues despite errors

### Actionability

✅ Clear error messages
✅ Fix suggestions
✅ Step-by-step instructions
✅ Links to documentation

### Transparency

✅ All errors visible
✅ Recovery actions shown
✅ Retry attempts tracked
✅ Nothing hidden

## 🚨 When to Intervene

### Immediate Intervention Required

🚨 **Multiple 403 errors**
→ Fix GitHub token permissions

🚨 **Repository not accessible**
→ Check owner/name in .env

🚨 **All tasks failing**
→ Check project configuration

### Monitor and Wait

⚠️ **Occasional 404s**
→ Normal, system handles it

⚠️ **Retry in progress**
→ Let it complete

⚠️ **Network timeouts**
→ Usually self-resolves

### No Action Needed

✅ **Successfully recovered**
✅ **Task skipped** (after retries)
✅ **Rate limit** (auto-waiting)

## 📚 Related Documentation

- **FIX_GITHUB_TOKEN.md** - Fix token permissions
- **AUTONOMOUS_MODE.md** - Full autonomous mode docs
- **TROUBLESHOOTING.md** - General troubleshooting

---

**Errors are now visible and manageable!** 🛡️

The system handles most errors automatically, and clearly shows you when manual intervention is needed.
