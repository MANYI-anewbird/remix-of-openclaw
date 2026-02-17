from __future__ import annotations

from dataclasses import dataclass

from open_claw.skill import Skill


@dataclass
class DryRunResult:
    output: str
    token_count: int
    skill_name: str


def dry_run(skill: Skill, prompt: str) -> DryRunResult:
    skill.validate_or_raise()
    output = (
        f"[dry-run] Skill '{skill.meta.name}' received prompt: {prompt!r}\n"
        f"Description: {skill.meta.description}\n"
        f"Files: {', '.join(skill.file_paths())}\n"
        f"(No remote execution — local dry run only)"
    )
    return DryRunResult(
        output=output,
        token_count=len(prompt.split()),
        skill_name=skill.meta.name,
    )
