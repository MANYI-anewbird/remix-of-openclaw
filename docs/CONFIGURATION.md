# Configuration Guide

This guide covers all configuration options for Money Maker Bot, including environment variables, skill settings, and advanced customization.

## Environment Variables

### Required Variables

| Variable            | Description                       | Example      |
| ------------------- | --------------------------------- | ------------ |
| `ANTHROPIC_API_KEY` | Your Anthropic API key for Claude | `sk-ant-...` |
| `OPENAI_API_KEY`    | Alternative: OpenAI API key       | `sk-...`     |

### Optional Variables

| Variable        | Description               | Default           |
| --------------- | ------------------------- | ----------------- |
| `DEFAULT_MODEL` | AI model to use           | `claude-3-sonnet` |
| `MAX_TOKENS`    | Maximum response tokens   | `4096`            |
| `TEMPERATURE`   | Response creativity (0-1) | `0.7`             |
| `LOG_LEVEL`     | Logging verbosity         | `info`            |

## Skill Configuration

### Sports Betting Skill

Configure the sports betting analysis skill in your `.env`:

```env
# The Odds API key for live odds data
ODDS_API_KEY=your_odds_api_key

# Default sport to analyze
DEFAULT_SPORT=nba

# Minimum edge threshold for value bets (percentage)
MIN_EDGE_THRESHOLD=5

# Kelly Criterion fraction (conservative = 0.25, aggressive = 0.5)
KELLY_FRACTION=0.25
```

### NFT Tracker Skill

```env
# Ethereum RPC endpoint
ETH_RPC_URL=https://mainnet.infura.io/v3/YOUR_KEY

# OpenSea API key (optional, for enhanced data)
OPENSEA_API_KEY=your_opensea_key

# Collections to track (comma-separated)
TRACKED_COLLECTIONS=boredapeyachtclub,mutant-ape-yacht-club
```

### Data Visualization Skill

```env
# Chart output format
CHART_FORMAT=png

# Default chart dimensions
CHART_WIDTH=800
CHART_HEIGHT=600

# Color scheme
CHART_THEME=dark
```

## Advanced Configuration

### Rate Limiting

Control API request rates to avoid hitting limits:

```env
# Requests per minute
RATE_LIMIT_RPM=60

# Concurrent requests
MAX_CONCURRENT_REQUESTS=5
```

### Caching

Enable response caching for faster repeated queries:

```env
# Enable caching
ENABLE_CACHE=true

# Cache TTL in seconds
CACHE_TTL=300

# Cache storage (memory or redis)
CACHE_STORAGE=memory
```

### Logging

Configure detailed logging for debugging:

```env
# Log level: debug, info, warn, error
LOG_LEVEL=info

# Log format: json or pretty
LOG_FORMAT=pretty

# Log file path (optional)
LOG_FILE=/var/log/money-maker-bot.log
```

## Docker Configuration

When running with Docker, pass environment variables:

```bash
docker run -d \
  -e ANTHROPIC_API_KEY=your_key \
  -e ODDS_API_KEY=your_odds_key \
  -e DEFAULT_SPORT=nba \
  money-maker-bot
```

Or use a `.env` file:

```bash
docker run -d --env-file .env money-maker-bot
```

## Security Best Practices

1. **Never commit API keys** - Use environment variables or `.env` files
2. **Rotate keys regularly** - Update API keys periodically
3. **Use least privilege** - Only enable skills you need
4. **Monitor usage** - Track API calls to detect anomalies

## Troubleshooting

### Common Issues

**"API key not found"**

- Ensure your `.env` file exists and contains the required keys
- Check that environment variables are properly exported

**"Rate limit exceeded"**

- Reduce `RATE_LIMIT_RPM` value
- Enable caching to reduce API calls

**"Skill not loading"**

- Verify skill is listed in `skills/` directory
- Check skill configuration in `.env`

### Getting Help

- Check the [README](../README.md) for quick start guide
- Review [SKILLS.md](../SKILLS.md) for skill-specific documentation
- Open an issue on GitHub for bugs or feature requests
