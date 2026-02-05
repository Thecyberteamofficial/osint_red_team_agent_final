#!/bin/bash
# run.sh - Convenient script to run the OSINT agent

echo "🔍 OSINT Red Team Agent"
echo "======================="
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "⚠️  Virtual environment not found. Creating one..."
    python -m venv venv
    echo "✓ Virtual environment created"
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Check if dependencies are installed
if ! python -c "import openai" 2>/dev/null; then
    echo "📦 Installing dependencies..."
    pip install -r osint_red_team_agent/requirements.txt
    echo "✓ Dependencies installed"
fi

# Check for OpenAI API key
if [ -z "$OPENAI_API_KEY" ]; then
    echo ""
    echo "⚠️  WARNING: OPENAI_API_KEY is not set!"
    echo "To set it, run: export OPENAI_API_KEY='your-api-key-here'"
    echo ""
    read -p "Press Enter to continue in demo mode, or Ctrl+C to exit..."
fi

# Run the agent
echo ""
python -m osint_red_team_agent.main

# Deactivate virtual environment
deactivate
