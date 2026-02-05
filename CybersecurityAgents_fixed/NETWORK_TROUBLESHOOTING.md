# 🌐 Network Connection Issues - Troubleshooting Guide

If you're seeing "Connection error" when running the OSINT agent, here's how to fix it:

## Common Causes

1. **Firewall blocking OpenAI API**
2. **Corporate/School network restrictions**
3. **VPN or proxy interference**
4. **No internet connection**
5. **Antivirus software blocking**

---

## 🔧 Quick Fixes

### Fix 1: Check Internet Connection
```bash
# Test if you can reach the internet
ping google.com

# Test if you can reach OpenAI
ping api.openai.com
```

### Fix 2: Disable VPN Temporarily
If you're using a VPN, try disabling it and running again:
```bash
# Disconnect VPN, then:
python -m osint_red_team_agent.main
```

### Fix 3: Check Firewall (Windows)
1. Open **Windows Defender Firewall**
2. Click **"Allow an app through firewall"**
3. Find **Python** and ensure both Private and Public are checked
4. Or temporarily disable firewall to test

### Fix 4: Try Different Network
- Switch from WiFi to mobile hotspot
- Try from a different location
- Use your phone's internet

### Fix 5: Set HTTP Proxy (if behind corporate proxy)
```bash
# If your company uses a proxy
export HTTP_PROXY=http://proxy.company.com:8080
export HTTPS_PROXY=http://proxy.company.com:8080
python -m osint_red_team_agent.main
```

---

## 💡 Workaround: Use Static Mode

**Good news!** I've updated the agent to provide **static OSINT guidance** even when the API fails. 

The latest version (v3) now includes fallback information, so you'll still get useful OSINT guidance even with connection errors!

### What You'll Get in Static Mode:
- ✅ Specific websites and databases to search
- ✅ Search operators and techniques
- ✅ Step-by-step instructions
- ✅ Direct links to resources

It won't be AI-generated, but it's still very useful OSINT information!

---

## 🧪 Test OpenAI Connection

Create a simple test to check if you can reach OpenAI:

```bash
python3 << 'EOF'
import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

try:
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": "Say 'hello'"}],
        max_tokens=10,
        timeout=10
    )
    print("✅ SUCCESS! Connected to OpenAI API")
    print(f"Response: {response.choices[0].message.content}")
except Exception as e:
    print(f"❌ FAILED: {e}")
EOF
```

---

## 🏢 Are You on a Corporate/School Network?

Many organizations block API services like OpenAI. Options:

1. **Use personal hotspot** - Most reliable
2. **Ask IT department** - Request api.openai.com be whitelisted
3. **Use from home** - Run on personal network
4. **Use static mode** - Still get useful OSINT guidance

---

## 📱 Mobile Hotspot Method (Recommended)

If you keep getting connection errors:

1. **Enable hotspot on your phone**
2. **Connect your computer to phone's WiFi**
3. **Run the agent** - Should work now!

This bypasses any corporate/network restrictions.

---

## 🔍 What the Updated Agent Does Now

Even with connection errors, you get:

### Social Media Domain:
```
OSINT Guide for Social Media Research on [Name]:

1. LINKEDIN (www.linkedin.com)
   - Search by name, location, company, school
   - Profile shows: work history, education, skills
   - Use Google: site:linkedin.com/in "[Name]"

2. GITHUB (github.com)
   - Search username variations
   - Shows: repositories, contributions
   
[...more detailed guidance]
```

### And 4 other domains with similar detailed instructions!

---

## ✅ Solution Summary

**Short term:** Download the updated v3 zip file which includes static OSINT guidance as fallback

**Long term:** Fix network access to OpenAI:
1. Check firewall settings
2. Try different network
3. Disable VPN temporarily
4. Use mobile hotspot
5. Contact IT if on corporate network

---

## 🆘 Still Having Issues?

If none of these work, you have two options:

### Option A: Use Static Mode
The updated agent provides comprehensive OSINT guidance without needing OpenAI

### Option B: Alternative Implementation
I can create a version that uses:
- Free Google Search API
- Web scraping
- Other free OSINT tools

Let me know which you prefer!
