# 🔧 Fix GitHub Token Permissions

Your GitHub token doesn't have the required permissions to create repositories.

## 🚨 The Error

```
Error creating repository: Resource not accessible by personal access token: 403
```

This means your current token is missing necessary scopes.

## ✅ Solution: Create a New Token

### Step 1: Generate New GitHub Token

1. **Go to:** https://github.com/settings/tokens/new

2. **Fill in:**

   - **Note:** `AI Software House - Full Access`
   - **Expiration:** `90 days` (or your preference)

3. **SELECT THESE SCOPES** (this is critical!):

   **Repository Access:**

   ```
   ☑️ repo (check the main box - this auto-checks all sub-items)
      ☑️ repo:status
      ☑️ repo_deployment
      ☑️ public_repo
      ☑️ repo:invite
      ☑️ security_events
   ```

   **Workflow:**

   ```
   ☑️ workflow
   ```

   **Packages:**

   ```
   ☑️ write:packages
      ☑️ read:packages
   ```

   **Projects:**

   ```
   ☑️ project
      ☑️ read:project
   ```

   **Optional (for repo deletion/management):**

   ```
   ☑️ delete_repo
   ```

   **If using Organizations:**

   ```
   ☑️ admin:org
      ☑️ read:org
      ☑️ write:org
   ```

4. **Click "Generate token"**

5. **COPY THE TOKEN IMMEDIATELY** - it starts with `ghp_`
   - You won't be able to see it again!

### Step 2: Update Your `.env` File

Open your `.env` file in any text editor:

```bash
# In VS Code:
code .env

# Or in any text editor you prefer
```

Find this line:

```env
GITHUB_TOKEN=...
```

Replace it with your NEW token:

```env
GITHUB_TOKEN=ghp_your_new_token_here
```

**Save the file!**

### Step 3: Verify It Works

```bash
source venv/bin/activate
python -m src.main config
```

You should see:

```
✓ GitHub Token configured
```

### Step 4: Test Repository Creation

You can test it with the helper script:

```bash
source venv/bin/activate
python scripts/setup_github.py
```

This will verify your token can create repositories.

## 🎯 Quick Checklist

Before you start:

- [ ] New token created with **all required scopes**
- [ ] Token copied (starts with `ghp_`)
- [ ] `.env` file updated with new token
- [ ] File saved
- [ ] Configuration verified with `python -m src.main config`

## 🔐 Security Note

Your old token in `.env` is now visible in this conversation. After you update to the new token:

1. **Revoke the old token** at https://github.com/settings/tokens
2. Never share your `.env` file
3. Make sure `.env` is in `.gitignore` (it already is!)

## ⚠️ Common Mistakes

1. **Not checking the main "repo" box** - you need ALL repo permissions
2. **Forgetting "workflow" scope** - required for GitHub Actions
3. **Forgetting "project" scope** - needed for project boards
4. **Not saving the file** after editing

## 🆘 Still Not Working?

If you still get 403 errors after updating:

1. Double-check you copied the entire token (they're long!)
2. Make sure there are no spaces before/after the token in `.env`
3. Verify the token has the repo scope at: https://github.com/settings/tokens
4. Try creating a test repository manually on GitHub to verify your account can create repos

## 🚀 Once Fixed

After fixing the token, retry your task:

```bash
python -m src.main start
```

Your AI team will be able to create repositories and manage your projects!

---

**Need help?** The token settings page shows which scopes each token has. Make sure your new token shows all the scopes listed above.
