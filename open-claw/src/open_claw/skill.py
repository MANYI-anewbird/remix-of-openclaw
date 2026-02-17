from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from open_claw.schema import SkillMeta

SKILL_MD = "SKILL.md"
MAX_BUNDLE_SIZE_BYTES = 5 * 1024 * 1024  # 5 MB


class ValidationError(Exception):
    def __init__(self, errors: list[str]) -> None:
        self.errors = errors
        super().__init__(f"Validation failed: {'; '.join(errors)}")


@dataclass
class Skill:
    directory: Path
    meta: SkillMeta
    readme_text: str

    @classmethod
    def from_directory(cls, path: str | Path) -> Skill:
        directory = Path(path).resolve()
        if not directory.is_dir():
            raise FileNotFoundError(f"Not a directory: {directory}")
        skill_md = directory / SKILL_MD
        if not skill_md.exists():
            raise FileNotFoundError(f"{SKILL_MD} not found in {directory}")
        raw = skill_md.read_text(encoding="utf-8")
        meta = _parse_frontmatter(raw)
        return cls(directory=directory, meta=meta, readme_text=raw)

    def validate(self) -> list[str]:
        errors = self.meta.validate()
        bundle_size = _compute_bundle_size(self.directory)
        if bundle_size > MAX_BUNDLE_SIZE_BYTES:
            mb = bundle_size / (1024 * 1024)
            errors.append(f"Bundle size {mb:.1f} MB exceeds 5 MB limit")
        if not self.readme_text.strip():
            errors.append("SKILL.md is empty")
        return errors

    def validate_or_raise(self) -> None:
        errors = self.validate()
        if errors:
            raise ValidationError(errors)

    def file_paths(self) -> list[str]:
        paths: list[str] = []
        for root, _dirs, files in os.walk(self.directory):
            for name in files:
                full = Path(root) / name
                rel = full.relative_to(self.directory)
                if rel.parts[0] == ".git":
                    continue
                paths.append(str(rel))
        paths.sort()
        return paths


def _parse_frontmatter(raw: str) -> SkillMeta:
    stripped = raw.strip()
    if not stripped.startswith("---"):
        raise ValueError("SKILL.md must start with YAML frontmatter (---)")
    end = stripped.index("---", 3)
    yaml_block = stripped[3:end].strip()
    return SkillMeta.from_yaml(yaml_block)


def _compute_bundle_size(directory: Path) -> int:
    total = 0
    for root, _dirs, files in os.walk(directory):
        for name in files:
            full = Path(root) / name
            if full.relative_to(directory).parts[0] == ".git":
                continue
            total += full.stat().st_size
    return total
