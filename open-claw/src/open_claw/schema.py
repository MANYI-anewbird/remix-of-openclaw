from __future__ import annotations

import re
from dataclasses import dataclass, field

import yaml

REQUIRED_FIELDS = ("name", "description")
MAX_DESCRIPTION_CHARS = 160
SLUG_PATTERN = re.compile(r"^[a-z0-9][a-z0-9-]*[a-z0-9]$")


@dataclass(frozen=True)
class SkillMeta:
    name: str
    description: str
    version: str = "0.1.0"
    author: str | None = None
    tags: list[str] = field(default_factory=list)

    @classmethod
    def from_yaml(cls, raw: str) -> SkillMeta:
        data = yaml.safe_load(raw)
        if not isinstance(data, dict):
            raise ValueError("Frontmatter must be a YAML mapping")
        missing = [f for f in REQUIRED_FIELDS if f not in data]
        if missing:
            raise ValueError(f"Missing required fields: {', '.join(missing)}")
        return cls(
            name=str(data["name"]),
            description=str(data["description"]),
            version=str(data.get("version", "0.1.0")),
            author=str(data["author"]) if "author" in data else None,
            tags=[str(t) for t in data.get("tags", [])],
        )

    def validate(self) -> list[str]:
        errors: list[str] = []
        if not self.name.strip():
            errors.append("name must not be empty")
        if not SLUG_PATTERN.match(self.name):
            errors.append(
                f"name '{self.name}' is not a valid slug "
                "(lowercase alphanumeric and hyphens only)"
            )
        if len(self.description) > MAX_DESCRIPTION_CHARS:
            errors.append(
                f"description exceeds {MAX_DESCRIPTION_CHARS} chars "
                f"({len(self.description)})"
            )
        if not self.description.strip():
            errors.append("description must not be empty")
        return errors
