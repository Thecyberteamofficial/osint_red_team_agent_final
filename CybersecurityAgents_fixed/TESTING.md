# 🧪 TESTING GUIDE

This guide will help you verify that all fixes are working correctly.

## Pre-Flight Checklist

Before testing, ensure you have:
- [ ] Python 3.8+ installed
- [ ] Git Bash or terminal access
- [ ] OpenAI API key (optional for initial testing)

---

## Test 1: Demo Mode (No API Key)

This tests that the program runs without OpenAI credentials.

```bash
cd ~/AIAgents/CybersecurityAgents
python -m osint_red_team_agent.main
```

**Expected Output:**
```
⚠️  WARNING: 'openai' package is not installed!
Please install it with: pip install openai
Running in DEMO MODE - no actual searches will be performed.

Enter the name of the person to search (or press Enter for 'John Doe'): 
```

**✅ PASS if:**
- Program starts without crashing
- Warning message appears
- Input prompt is shown

---

## Test 2: Dependencies Installation

Install required packages:

```bash
pip install -r osint_red_team_agent/requirements.txt
```

**Expected Output:**
```
Successfully installed PyYAML-6.0.1 openai-1.x.x requests-2.x.x ...
```

**✅ PASS if:**
- All packages install without errors
- No dependency conflicts

---

## Test 3: Demo Mode with OpenAI Package

Run again after installing packages (still without API key):

```bash
python -m osint_red_team_agent.main
```

**Expected Output:**
```
⚠️  WARNING: OPENAI_API_KEY environment variable is not set!
Please set it with: export OPENAI_API_KEY='your-api-key-here'
Running in DEMO MODE - no actual searches will be performed.

Enter the name of the person to search (or press Enter for 'John Doe'): John Doe

🔍 Starting OSINT search for: John Doe
============================================================

🎯 Target: John Doe
🔧 Execution Mode: LIVE

📋 Running 5 agents...

  ▶ Running SocialAgent (social_media)...
    ✓ SocialAgent completed - Found 1 results
  ▶ Running BusinessAgent (business_filings)...
    ✓ BusinessAgent completed - Found 1 results
  ▶ Running CourtsAgent (courts)...
    ✓ CourtsAgent completed - Found 1 results
  ▶ Running LicenseAgent (licenses)...
    ✓ LicenseAgent completed - Found 1 results
  ▶ Running PropertyAgent (property_records)...
    ✓ PropertyAgent completed - Found 1 results

============================================================
✅ OSINT Search Complete!
============================================================

Results:
{
  "target": "John Doe",
  "execution_mode": "LIVE",
  ...
}
```

**✅ PASS if:**
- All 5 agents run successfully
- Each agent shows "✓ completed"
- JSON results are returned
- No Python errors or crashes

---

## Test 4: With OpenAI API Key (Live Mode)

Set your API key and run:

```bash
export OPENAI_API_KEY='sk-your-actual-key-here'
python -m osint_red_team_agent.main
```

**Expected Output:**
```
Enter the name of the person to search (or press Enter for 'John Doe'): Test Person

🔍 Starting OSINT search for: Test Person
============================================================

🎯 Target: Test Person
🔧 Execution Mode: LIVE

📋 Running 5 agents...

  ▶ Running SocialAgent (social_media)...
    ✓ SocialAgent completed - Found 1 results
  ...
```

**✅ PASS if:**
- No API key warning appears
- Agents return actual OpenAI-generated content
- Results contain detailed information
- No OpenAI API errors

---

## Test 5: Custom Name Input

Test user input:

```bash
python -m osint_red_team_agent.main
```

**When prompted, enter:** `Elon Musk`

**✅ PASS if:**
- Program accepts custom name
- Name appears in search output
- Results reference the custom name

---

## Test 6: Run Script

Test the automated run script:

```bash
./run.sh
```

**✅ PASS if:**
- Script checks for dependencies
- Virtual environment is created/activated
- Program runs successfully

---

## Common Issues & Solutions

### Issue: "ModuleNotFoundError: No module named 'openai'"
**Solution:**
```bash
pip install -r osint_red_team_agent/requirements.txt
```

### Issue: "FileNotFoundError: Allowlist not found"
**Solution:** Make sure you're in the correct directory:
```bash
cd ~/AIAgents/CybersecurityAgents
```

### Issue: "Permission denied: ./run.sh"
**Solution:**
```bash
chmod +x run.sh
```

### Issue: OpenAI API returns errors
**Possible causes:**
1. Invalid API key - check https://platform.openai.com/api-keys
2. No credits - check https://platform.openai.com/usage
3. Rate limits - wait a few seconds between tests

---

## Verification Checklist

After running all tests, verify:

- [x] **Test 1 PASSED** - Demo mode works without API key
- [x] **Test 2 PASSED** - Dependencies install correctly
- [x] **Test 3 PASSED** - Demo mode works with packages installed
- [x] **Test 4 PASSED** - Live mode works with API key
- [x] **Test 5 PASSED** - Custom names work
- [x] **Test 6 PASSED** - Run script works

---

## Expected File Structure

After setup, you should have:

```
CybersecurityAgents/
├── README.md                    ✅
├── QUICKSTART.md               ✅
├── CHANGELOG.md                ✅
├── TESTING.md                  ✅ (this file)
├── run.sh                      ✅
├── .gitignore                  ✅
└── osint_red_team_agent/
    ├── __init__.py             ✅
    ├── main.py                 ✅ (FIXED)
    ├── requirements.txt        ✅ (UPDATED)
    ├── agents/
    │   ├── __init__.py         ✅
    │   ├── base.py            ✅
    │   └── openai_osint.py    ✅ (FIXED)
    ├── core/
    │   ├── __init__.py         ✅
    │   ├── orchestrator.py    ✅ (FIXED)
    │   ├── target.py          ✅ (FIXED)
    │   ├── guardrails.py      ✅
    │   └── execution_mode.py  ✅
    ├── config/
    │   └── allowlist.yaml     ✅
    └── utils/
        └── __init__.py         ✅
```

---

## Success Criteria

Your OSINT agent is working correctly if:

1. ✅ All tests pass
2. ✅ No Python errors or crashes
3. ✅ All 5 agents execute successfully
4. ✅ Results are returned in JSON format
5. ✅ Demo mode works without API key
6. ✅ Live mode works with API key

---

## Need Help?

If any tests fail:
1. Check the TROUBLESHOOTING section in README.md
2. Review the CHANGELOG.md to see what was fixed
3. Verify you're using the fixed version of the code
4. Make sure all files are in the correct locations

---

**Congratulations!** If all tests pass, your OSINT Red Team Agent is fully operational! 🎉
