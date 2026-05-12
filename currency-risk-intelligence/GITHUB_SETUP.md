# GitHub Setup & Deployment Guide

## 🚀 Push Your Project to GitHub

### Step 1: Create GitHub Repository
1. Go to https://github.com/new
2. Create a new repository called `Currency-Risk-Intelligence`
3. **Do NOT initialize with README** (you already have one)
4. Click "Create repository"

### Step 2: Add Remote & Push

```bash
cd /workspaces/Final-Project/currency-risk-intelligence

# Initialize git (if not already done)
git init

# Add your GitHub repo as remote
git remote add origin https://github.com/YOUR_USERNAME/Currency-Risk-Intelligence.git

# Rename branch to main
git branch -M main

# Add all files
git add .

# Commit
git commit -m "Initial commit: Currency Risk Intelligence 3-Agent System"

# Push to GitHub
git push -u origin main
```

---

## 🤖 GitHub Actions Workflows

This project includes **2 GitHub Actions workflows**:

### Workflow 1: Code Quality Check (`test.yml`)
**Runs automatically** on every push/pull request
- ✅ Validates Python syntax
- ✅ Checks all required files exist
- ✅ Verifies .env.example format
- ✅ Ensures .env is in .gitignore (security check)

**View results:**
1. Go to your GitHub repo
2. Click "Actions" tab
3. See workflow status

### Workflow 2: Manual Analysis (`analyze.yml`)
**Runs when you manually trigger it**
- 🚀 Uses your API key (stored as GitHub Secret)
- 🔄 Runs the full 3-agent analysis
- 📊 Generates currency report
- 💾 Saves report as artifact

---

## ⚙️ Setup GitHub Secrets

To run the analysis workflow, you need to store your API key securely:

### Add Your API Key as Secret:

1. **Go to GitHub repo Settings:**
   - Click ⚙️ **Settings** tab
   - Left sidebar → "Secrets and variables" → **Actions**

2. **Create new secret:**
   - Click **"New repository secret"**
   - Name: `EXCHANGERATE_API_KEY`
   - Value: `your_actual_api_key_from_exchangerate_host`
   - Click **"Add secret"**

**⚠️ Your API key is now encrypted and never exposed in logs!**

---

## ▶️ Manually Run Analysis on GitHub

### Once you set up the secret:

1. **Go to Actions tab** on GitHub
2. **Select workflow:** "Currency Risk Analysis Report"
3. **Click "Run workflow"** → Dropdown arrow → **"Run workflow"**
4. **Fill in inputs:**
   - Base Currency: `USD` (or any currency)
   - Target Currencies: `EUR,GBP,JPY,CHF` (comma-separated)
   - Amount: `1000`
5. **Click "Run workflow"** green button
6. **Watch it run** in real-time
7. **Download report:**
   - Click the workflow run
   - Scroll down to "Artifacts"
   - Download "currency-analysis-report"

---

## 📋 What Happens in GitHub Actions

### Code Quality Workflow (Auto-runs)
```
Every push to main branch
       ↓
GitHub downloads your code
       ↓
Installs Python 3.10
       ↓
Runs: pip install -r requirements.txt
       ↓
Validates all Python files
       ↓
Checks file structure
       ↓
Reports ✅ or ❌ status
```

### Manual Analysis Workflow
```
You click "Run workflow"
       ↓
GitHub installs Python & dependencies
       ↓
Sets up Ollama (AI model)
       ↓
Downloads qwen3:8b model (~5GB)
       ↓
Runs currency analysis
       ↓
Saves report as artifact
       ↓
You download the report
```

---

## 🔒 Security Best Practices

✅ **API Key Protection:**
- Stored as GitHub Secret (encrypted)
- Never exposed in logs
- Never committed to repo
- Automatically injected at runtime

✅ **Repository Security:**
- `.env` file in `.gitignore` (never committed)
- No sensitive data in code
- `.env.example` shows template only

✅ **Workflow Security:**
- Workflows run in isolated environments
- Only you can trigger manual workflows
- Artifacts auto-delete after 30 days

---

## 📊 View Workflow Runs

1. Go to your GitHub repo
2. Click **"Actions"** tab
3. You see all workflow runs
4. Click a run to see details
5. Click a job to see logs

**Green checkmark** = Success ✅  
**Red X** = Failed ❌

---

## 🐛 Troubleshooting on GitHub

### Workflow fails with "API key not found"
- Go to Settings → Secrets and variables → Actions
- Make sure `EXCHANGERATE_API_KEY` is set correctly
- Check that secret value (paste your actual API key)

### "No artifacts available"
- Analysis might still be running (check status)
- Analysis failed (check workflow logs for error)
- Artifacts expire after 30 days

### "Ollama timeout"
- Ollama setup takes time on GitHub servers
- First run is slow (downloading model)
- Retry the workflow

### Python syntax errors
- Check the workflow logs for specific line
- Fix the error locally
- Commit and push again

---

## 🎯 Quick Reference

| Task | Where |
|------|-------|
| View code | GitHub → Code tab |
| Run tests | GitHub → Actions → Select "Code Quality Check" |
| Run analysis | GitHub → Actions → Select "Currency Risk Analysis" → Run workflow |
| View results | Workflow run → Artifacts → Download |
| Add API key | Settings → Secrets and variables → Actions |
| View logs | Actions → Click workflow run → Click job |

---

## 💡 Tips

- **Frequent pushes** = Workflow runs after each push (check status)
- **Manual workflow** = Great for demos (shows real-world analysis)
- **Artifacts** = Download reports and share with others
- **PR Preview** = Code quality check runs on pull requests

---

## Next Steps

1. ✅ Push project to GitHub
2. ✅ Add GitHub Secret for API key
3. ✅ Trigger manual workflow to test
4. ✅ Download and view report artifact
5. ✅ Share on portfolio/resume!

**Your project now runs in the cloud on GitHub!** 🚀

---

## Still Want to Run Locally?

See main [README.md](README.md) for CLI and Web interface instructions.

```bash
# CLI version
python main.py

# Web version
python app.py
```
