#!/bin/bash
# Home AI Agent - Python Dependencies Installation Script

set -e

echo "=== Home AI Agent - Installing Dependencies ==="

# Detect Python version
PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
REQUIRED_MAJOR=3
REQUIRED_MINOR=11

echo "Detected Python version: $PYTHON_VERSION"

# Verify Python version
MAJOR=$(echo "$PYTHON_VERSION" | cut -d. -f1)
MINOR=$(echo "$PYTHON_VERSION" | cut -d. -f2)

if [[ $MAJOR -lt $REQUIRED_MAJOR ]] || [[ $MAJOR -eq $REQUIRED_MAJOR && $MINOR -lt $REQUIRED_MINOR ]]; then
    echo "ERROR: Python $REQUIRED_MAJOR.$REQUIRED_MINOR+ is required (found $PYTHON_VERSION)"
    echo "On Raspberry Pi, install with: sudo apt install python3.11 python3.11-venv"
    exit 1
fi

# Create virtual environment if it doesn't exist
if [[ ! -d ".venv" ]]; then
    echo ">>> Creating virtual environment..."
    python3 -m venv .venv
fi

# Activate virtual environment
echo ">>> Activating virtual environment..."
source .venv/bin/activate

# Upgrade pip
echo ">>> Upgrading pip..."
pip install --upgrade pip

# Install production dependencies
echo ">>> Installing production dependencies..."
if [[ -f "requirements.txt" ]]; then
    pip install -r requirements.txt
else
    echo "WARNING: requirements.txt not found"
fi

# Install development dependencies
echo ">>> Installing development dependencies..."
if [[ -f "requirements-dev.txt" ]]; then
    pip install -r requirements-dev.txt
else
    echo "WARNING: requirements-dev.txt not found"
fi

# Install the package in editable mode
if [[ -f "pyproject.toml" ]]; then
    echo ">>> Installing package in editable mode..."
    pip install -e .
fi

# Verify installation
echo ""
echo "=== Verifying Installation ==="
echo "Installed packages:"
pip list --format=freeze | grep -E "(sqlalchemy|aiosqlite|prometheus-client|pytest|mypy|ruff)"

# Run quick verification
echo ""
echo "=== Running Quick Verification ==="
python -c "import sqlalchemy; print(f'SQLAlchemy version: {sqlalchemy.__version__}')"
python -c "import aiosqlite; print(f'aiosqlite imported successfully')"
python -c "import prometheus_client; print(f'prometheus_client imported successfully')"
python -c "from pathlib import Path; print(f'Python {PYTHON_VERSION} ready')"

echo ""
echo "=== Installation Complete ==="
echo "Virtual environment: $(pwd)/.venv"
echo "Python version: $PYTHON_VERSION"
echo ""
echo "To activate the environment in a new shell:"
echo "  source .venv/bin/activate"
echo ""
echo "To verify installation:"
echo "  pytest --collect-only"