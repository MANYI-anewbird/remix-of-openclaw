# Quick Start Guide

Get Money Maker Bot running in under 5 minutes.

## Prerequisites

- Node.js 22 or higher
- pnpm (recommended) or npm
- API keys for financial data (optional but recommended)

## Installation

```bash
# Clone the repository
git clone https://github.com/ianalloway/Money-maker-bot.git
cd Money-maker-bot

# Install dependencies
pnpm install
pnpm build

# Run the onboarding wizard
pnpm clawdbot onboard --install-daemon
```

## First Run

Start the gateway:

```bash
pnpm clawdbot gateway --port 18789 --verbose
```

You should see output indicating the gateway is running and ready to accept connections.

## Test Your Setup

Send a test message to verify everything works:

```bash
pnpm clawdbot agent --message "What sports games are happening today?"
```

## Add Financial Skills

To enable the custom financial skills, add these environment variables:

```bash
# Sports betting odds (get free key at the-odds-api.com)
export ODDS_API_KEY="your-api-key"

# NFT tracking (optional - Reservoir API works without key)
export OPENSEA_API_KEY="your-opensea-key"
```

## Next Steps

- Read the [Configuration Guide](./CONFIGURATION.md) for advanced setup
- Check [Troubleshooting](./TROUBLESHOOTING.md) if you run into issues
- Explore the [Skills Documentation](./SKILLS.md) for all available commands

## Common First Commands

```bash
# Get NBA betting odds
"Show me NBA spreads for tonight's games"

# Check NFT floor prices
"What's the BAYC floor price right now?"

# Visualize data
"Create a bar chart of my portfolio: BTC 45%, ETH 30%, SOL 25%"
```

## Support

- GitHub Issues: [github.com/ianalloway/Money-maker-bot/issues](https://github.com/ianalloway/Money-maker-bot/issues)
- Discord: Join the OpenClaw community
