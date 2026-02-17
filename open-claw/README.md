# open-claw

A lightweight Python SDK for building, testing, and publishing [OpenClaw](https://github.com/openclaw/openclaw) skills locally before pushing to ClawHub.

## Quick Start

```bash
pip install open-claw
```

```python
from open_claw import Skill, SkillTest

skill = Skill.from_directory("./my-skill")
skill.validate()      # checks SKILL.md frontmatter, file structure, size limits
skill.dry_run("What is the weather in NYC?")  # local execution without publishing
```

## Project Structure

```
open-claw/
├── src/
│   └── open_claw/
│       ├── __init__.py        # public API
│       ├── skill.py           # Skill loader and validator
│       ├── runner.py          # local dry-run executor
│       ├── publisher.py       # ClawHub publish client
│       └── schema.py          # SKILL.md frontmatter schema
├── tests/
│   └── test_skill.py
├── pyproject.toml
└── README.md
```

## Features

- **Validate** — lint SKILL.md frontmatter, check required files, enforce size limits before publishing
- **Dry Run** — execute a skill locally against sample inputs without hitting ClawHub
- **Publish** — push a validated skill bundle to ClawHub with one command
- **Schema Enforcement** — type-safe frontmatter parsing with clear error messages

## Usage

### Validate a skill

```python
from open_claw import Skill

skill = Skill.from_directory("./portfolio-rebalancer")
errors = skill.validate()
if errors:
    for e in errors:
        print(f"  {e}")
else:
    print("Skill is valid")
```

### Dry run

```python
result = skill.dry_run("Rebalance my portfolio to 60/40 stocks/bonds")
print(result.output)
print(f"Tokens used: {result.token_count}")
```

### Publish to ClawHub

```bash
export CLAWHUB_API_KEY=your_key
```

```python
from open_claw import Skill

skill = Skill.from_directory("./my-skill")
skill.publish()  # validates, bundles, and uploads to ClawHub
```

## Contributing

1. Fork the repo
2. Create a feature branch (`git checkout -b feat/your-feature`)
3. Make changes and add tests
4. Run `pytest` and `ruff check .`
5. Open a PR

## License

MIT
