# 🚀 QUICK START GUIDE

## Get Up and Running in 3 Steps

### Step 1: Set Your OpenAI API Key
```bash
export OPENAI_API_KEY='your-api-key-here'
```

**Don't have an API key?**
1. Go to https://platform.openai.com/api-keys
2. Sign up or log in
3. Create a new secret key
4. Copy and paste it in the command above

### Step 2: Install Dependencies
```bash
cd ~/AIAgents/CybersecurityAgents
pip install -r osint_red_team_agent/requirements.txt
```

### Step 3: Run the Agent
```bash
python -m osint_red_team_agent.main
```

That's it! The agent will prompt you for a name to search.

---

## 📝 Alternative: Use the Run Script

We've created an automated script that handles everything:

```bash
cd ~/AIAgents/CybersecurityAgents
./run.sh
```

This script will:
- Create a virtual environment (if needed)
- Install dependencies automatically
- Check for your API key
- Run the agent

---

## 🎯 Example Usage

```
$ python -m osint_red_team_agent.main

Enter the name of the person to search (or press Enter for 'John Doe'): Elon Musk

🔍 Starting OSINT search for: Elon Musk
============================================================

🎯 Target: Elon Musk
🔧 Execution Mode: LIVE

📋 Running 5 agents...

  ▶ Running SocialAgent (social_media)...
    ✓ SocialAgent completed - Found 1 results
  ▶ Running BusinessAgent (business_filings)...
    ✓ BusinessAgent completed - Found 1 results
  ...
```

---

## ⚡ Pro Tips

1. **Save your API key permanently:**
   Add to your `~/.bashrc` or `~/.bash_profile`:
   ```bash
   export OPENAI_API_KEY='your-api-key-here'
   ```

2. **Use a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r osint_red_team_agent/requirements.txt
   ```

3. **Check your API usage:**
   Monitor your usage at https://platform.openai.com/usage

---

## 🆘 Common Issues

**"OPENAI_API_KEY not set"**
- Run: `export OPENAI_API_KEY='your-key'`
- Make sure there are no spaces around the `=`
- Use single quotes around the key

**"ModuleNotFoundError"**
- Run: `pip install -r osint_red_team_agent/requirements.txt`
- Make sure you're in the CybersecurityAgents directory

**"Demo mode" message**
- Your API key isn't set correctly
- Try: `echo $OPENAI_API_KEY` to verify
- Re-export the key and restart your terminal

---

## 📖 Need More Help?

See the full README.md for detailed documentation.
