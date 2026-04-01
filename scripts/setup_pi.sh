#!/bin/bash
# Home AI Agent - Raspberry Pi Setup Script
# Run this script on a fresh Raspberry Pi OS Lite 64-bit installation

set -e

echo "=== Home AI Agent - Raspberry Pi Setup ==="

# Check if running as root
if [[ $EUID -ne 0 ]]; then
   echo "This script must be run as root (use sudo)"
   exit 1
fi

# Get the actual username (not root)
ACTUAL_USER=${SUDO_USER:-$USER}
echo "Running for user: $ACTUAL_USER"

# Update system
echo ">>> Updating system packages..."
apt update && apt upgrade -y

# Install required packages
echo ">>> Installing required packages..."
apt install -y \
    python3.11 \
    python3.11-venv \
    python3.11-dev \
    python3-pip \
    git \
    watchdog \
    vim \
    htop \
    i2c-tools \
    rng-tools

# Enable SSH
echo ">>> Enabling SSH..."
systemctl enable ssh
systemctl start ssh

# Configure system hardening
echo ">>> Hardening system..."

# Disable unnecessary services
systemctl disable bluetooth || true
systemctl stop bluetooth || true
systemctl disable avahi-daemon || true
systemctl stop avahi-daemon || true
systemctl disable cups || true
systemctl stop cups || true

# Configure swap (minimal for 8GB RAM)
echo ">>> Configuring swap..."
cat > /etc/dphys-swapfile << 'EOF'
CONF_SWAPSIZE=512
CONF_MAXSWAP=2048
EOF
systemctl restart dphys-swapfile || true

# Configure watchdog for auto-reboot on hang
echo ">>> Configuring watchdog..."
cat > /etc/watchdog.conf << 'EOF'
# Watchdog configuration for Home AI Agent
max-load-1 = 24
watchdog-device = /dev/watchdog
interval = 10
log-dir = /var/log/watchdog
pid-file = /var/run/home-ai-agent.pid
EOF
systemctl enable watchdog
systemctl start watchdog

# Create project directory structure
echo ">>> Creating project directories..."
PROJECT_DIR="/home/$ACTUAL_USER/home-ai-agent"
mkdir -p "$PROJECT_DIR"/{src/core,src/voice,src/memory,src/web_retrieval,src/iot,src/utils,src/vision}
mkdir -p "$PROJECT_DIR"/{tests/unit,tests/integration,tests/e2e}
mkdir -p "$PROJECT_DIR"/{config,data/database,data/memory/data/security/events,logs,models,scripts,docs}

# Set ownership
chown -R "$ACTUAL_USER:$ACTUAL_USER" "$PROJECT_DIR"

# Create systemd service file template
echo ">>> Creating systemd service template..."
cat > /etc/systemd/system/home-ai-agent.service << 'EOF'
[Unit]
Description=Home AI Agent - Voice-first Smart Home Assistant
Documentation=https://github.com/user/home-ai-agent
After=network.target network-online.target
Wants=network-online.target

[Service]
Type=notify
User=SET_ACTUAL_USER_HERE
Group=SET_ACTUAL_USER_HERE
WorkingDirectory=/home/SET_ACTUAL_USER_HERE/home-ai-agent
Environment="PATH=/home/SET_ACTUAL_USER_HERE/home-ai-agent/.venv/bin"
Environment="HOME_AI_CONFIG=/home/SET_ACTUAL_USER_HERE/home-ai-agent/config/default_config.yaml"
ExecStart=/home/SET_ACTUAL_USER_HERE/home-ai-agent/.venv/bin/python -m src.main
ExecReload=/bin/kill -HUP $MAINPID

# Restart configuration
Restart=on-failure
RestartSec=10
StartLimitInterval=300
StartLimitBurst=5

# Resource limits (8GB Pi, leave headroom)
MemoryMax=6G
MemoryHigh=5G
CPUAccounting=yes
CPUQuota=800%

# Security hardening
NoNewPrivileges=true
ProtectSystem=strict
ProtectHome=read-only
PrivateTmp=true
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=multi-user.target
EOF

# Replace placeholder with actual username
sed -i "s/SET_ACTUAL_USER_HERE/$ACTUAL_USER/g" /etc/systemd/system/home-ai-agent.service

# Reload systemd
systemctl daemon-reload

# Configure temperature logging cron job
echo ">>> Setting up temperature monitoring..."
(crontab -u "$ACTUAL_USER" -l 2>/dev/null; echo "* * * * * * * /usr/bin/vcgencmd measure_temp >> /var/log/pi_temp.log 2>&1") | crontab -u "$ACTUAL_USER" -

echo ""
echo "=== Setup Complete ==="
echo "Next steps:"
echo "1. Clone the Home AI Agent repository to /home/$ACTUAL_USER/home-ai-agent"
echo "2. Run: cd /home/$ACTUAL_USER/home-ai-agent && python3.11 -m venv .venv"
echo "3. Run: source .venv/bin/activate && pip install -r requirements.txt"
echo "4. Run: sudo systemctl enable home-ai-agent"
echo "5. Run: sudo systemctl start home-ai-agent"
echo ""
echo "SSH is enabled. Connect with: ssh $ACTUAL_USER@<PI_IP_ADDRESS>"