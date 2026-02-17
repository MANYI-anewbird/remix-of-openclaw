# Troubleshooting Guide

Common issues and solutions for Money Maker Bot.

## Installation Issues

### Node.js Version Mismatch

**Problem:** Build fails with syntax errors or module not found errors.

**Solution:** Ensure you're using Node.js 18 or higher:

```bash
node --version  # Should be v18.x or higher
nvm install 18
nvm use 18
```

### Package Installation Fails

**Problem:** `npm install` or `pnpm install` fails with dependency errors.

**Solution:**

1. Clear the package cache:
   ```bash
   npm cache clean --force
   rm -rf node_modules package-lock.json
   npm install
   ```
2. If using pnpm:
   ```bash
   pnpm store prune
   rm -rf node_modules pnpm-lock.yaml
   pnpm install
   ```

## API Key Issues

### "Invalid API Key" Error

**Problem:** Bot returns authentication errors when making requests.

**Solution:**

1. Verify your API key is correctly set in `.env`:
   ```bash
   cat .env | grep API_KEY
   ```
2. Ensure no extra whitespace or quotes around the key
3. Check that the key hasn't expired or been revoked

### Rate Limiting

**Problem:** Requests fail with 429 errors.

**Solution:**

1. The Odds API has a free tier limit of 500 requests/month
2. Check your usage at [the-odds-api.com](https://the-odds-api.com/)
3. Consider upgrading your plan or caching responses

## Skill Issues

### Skill Not Found

**Problem:** Bot says it can't find a skill you installed.

**Solution:**

1. Verify the skill is in the correct directory:
   ```bash
   ls ~/.openclaw/skills/
   ```
2. Check the skill's `SKILL.md` file exists and is valid
3. Restart the bot after installing new skills

### Skill Execution Fails

**Problem:** Skill starts but throws errors during execution.

**Solution:**

1. Check the skill's dependencies are installed
2. Verify required environment variables are set
3. Check the logs for detailed error messages:
   ```bash
   LOG_LEVEL=debug npm start
   ```

## Connection Issues

### WebSocket Disconnects

**Problem:** Bot frequently disconnects from chat platforms.

**Solution:**

1. Check your internet connection stability
2. Increase the reconnection timeout in config
3. Check if the platform's API is experiencing issues

### Timeout Errors

**Problem:** Requests timeout before completing.

**Solution:**

1. Increase the timeout in your config:
   ```env
   REQUEST_TIMEOUT=30000
   ```
2. Check if the external API is slow or down
3. Consider using a faster network connection

## Performance Issues

### High Memory Usage

**Problem:** Bot consumes too much RAM.

**Solution:**

1. Reduce the number of concurrent operations
2. Clear conversation history periodically
3. Restart the bot to free memory

### Slow Responses

**Problem:** Bot takes too long to respond.

**Solution:**

1. Use a faster AI model (e.g., `claude-3-haiku` instead of `claude-3-opus`)
2. Reduce `MAX_TOKENS` for shorter responses
3. Check if external APIs are slow

## Getting Help

If you're still having issues:

1. Check the [GitHub Issues](https://github.com/ianalloway/Money-maker-bot/issues)
2. Search existing discussions for similar problems
3. Open a new issue with:
   - Your Node.js version
   - Operating system
   - Full error message
   - Steps to reproduce

## Author

Ian Alloway - [ianalloway.xyz](https://ianalloway.xyz)
