# OSINT Red Team Agent

A multi-agent OSINT (Open Source Intelligence) framework that uses OpenAI to search and analyze public information about individuals across various domains.

## 🚀 Features

- **Multi-Agent Architecture**: 5 specialized agents for different information domains
  - Social Media Agent (LinkedIn, GitHub, etc.)
  - Business Filings Agent (Corporate records, SEC filings)
  - Courts Agent (Public court records)
  - License Agent (Professional licenses and certifications)
  - Property Agent (Property records and real estate)

- **OpenAI Integration**: Uses GPT-4 to intelligently search and analyze public information
- **Guardrails**: Built-in ethical constraints and domain filtering
- **Execution Modes**: Support for consented and live searches

## 📋 Prerequisites

- Python 3.8 or higher
- OpenAI API key
- Git Bash (Windows) or Terminal (Mac/Linux)

## 🔧 Installation

### 1. Navigate to the project directory
```bash
cd ~/AIAgents/CybersecurityAgents
```

### 2. Create a virtual environment (recommended)
```bash
python -m venv venv
source venv/bin/activate  # On Git Bash
# or
venv\Scripts\activate  # On Windows CMD
```

### 3. Install dependencies
```bash
pip install -r osint_red_team_agent/requirements.txt
```

### 4. Set up your OpenAI API key

**Option A: Using environment variable (recommended)**
```bash
export OPENAI_API_KEY='your-api-key-here'
```

**Option B: Create a .env file**
Create a file named `.env` in the project root:
```
OPENAI_API_KEY=your-api-key-here
```

**To get an OpenAI API key:**
1. Go to https://platform.openai.com/api-keys
2. Sign in or create an account
3. Click "Create new secret key"
4. Copy the key and save it securely

## 🎯 Usage

### Basic Usage

Run the OSINT agent with default settings:
```bash
python -m osint_red_team_agent.main
```

The program will prompt you to enter a name to search. You can:
- Enter a name to search for that person
- Press Enter to use the default name "John Doe"

### Example Output

```
Enter the name of the person to search (or press Enter for 'John Doe'): Jane Smith

🔍 Starting OSINT search for: Jane Smith
============================================================

🎯 Target: Jane Smith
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
  "target": "Jane Smith",
  "execution_mode": "LIVE",
  "timestamp": "2025-01-30T12:34:56.789Z",
  "total_agents": 5,
  "total_findings": 5,
  "results": [...]
}
```

## 📁 Project Structure

```
CybersecurityAgents/
└── osint_red_team_agent/
    ├── main.py                 # Entry point
    ├── requirements.txt        # Dependencies
    ├── agents/                 # Agent implementations
    │   ├── base.py            # Base agent class
    │   └── openai_osint.py    # OpenAI-powered agent
    ├── core/                   # Core functionality
    │   ├── orchestrator.py    # Coordinates agents
    │   ├── target.py          # Target data structure
    │   ├── guardrails.py      # Ethical constraints
    │   └── execution_mode.py  # Execution modes
    ├── config/                 # Configuration files
    │   └── allowlist.yaml     # Allowed domains
    └── utils/                  # Utility functions
```

## ⚙️ Configuration

### Allowlist Configuration

Edit `config/allowlist.yaml` to configure allowed domains:

```yaml
public_sources:
  social_media:
    - "linkedin.com"
    - "github.com"
  business_filings:
    - "*.sos.state.*"
  # ... more domains

blocked:
  requires_login: true
  data_brokers: true
```

## 🔒 Ethical Guidelines

This tool is designed for **ethical OSINT research only**:

✅ **Allowed:**
- Searching publicly available information
- Professional background checks (with consent)
- Academic research
- Security research

❌ **Not Allowed:**
- Stalking or harassment
- Accessing private/protected information
- Violating terms of service
- Any illegal activities

## 🐛 Troubleshooting

### Error: `OPENAI_API_KEY environment variable is not set`
**Solution:** Set your OpenAI API key as shown in the installation section.

### Error: `ModuleNotFoundError: No module named 'openai'`
**Solution:** Install dependencies:
```bash
pip install -r osint_red_team_agent/requirements.txt
```

### Error: `FileNotFoundError: Allowlist not found`
**Solution:** Ensure you're running from the correct directory:
```bash
cd ~/AIAgents/CybersecurityAgents
python -m osint_red_team_agent.main
```

### Program runs but shows "Demo mode"
**Solution:** Your OpenAI API key is not set correctly. Make sure to:
1. Set the environment variable: `export OPENAI_API_KEY='your-key'`
2. Restart your terminal or run the export command again
3. Verify it's set: `echo $OPENAI_API_KEY`

## 🔄 What Got Fixed

The following issues were corrected in this version:

1. ✅ **Missing `execution_mode` parameter** in `Orchestrator.__init__()`
2. ✅ **Missing `run()` method** in `Orchestrator` class
3. ✅ **Incorrect Target initialization** - Fixed constructor call
4. ✅ **Missing `consent` property** in Target class
5. ✅ **Missing `display_name` property** in Target class
6. ✅ **No actual OpenAI integration** - Added real API calls
7. ✅ **Missing `openai` package** in requirements.txt
8. ✅ **Missing `__init__.py` files** - Added for proper package structure
9. ✅ **No user interaction** - Added interactive name input
10. ✅ **Poor error messages** - Added comprehensive error handling

## 📝 API Usage Notes

- The tool uses `gpt-4o-mini` model for cost-effectiveness
- Each agent makes one API call per search
- Total cost per search: ~5 API calls
- Estimated cost: $0.01-0.02 per complete search

## 🤝 Contributing

This is a personal project for ethical OSINT research. Use responsibly.

## 📄 License

For educational and ethical security research purposes only.

## 🆘 Support

If you encounter any issues:
1. Check the troubleshooting section above
2. Verify your OpenAI API key is set correctly
3. Ensure all dependencies are installed
4. Make sure you're in the correct directory

---

**Remember:** Always use this tool ethically and legally. Respect privacy and follow all applicable laws and regulations.
