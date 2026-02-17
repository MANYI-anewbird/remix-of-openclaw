from __future__ import annotations

import textwrap
from pathlib import Path

import pytest

from open_claw.schema import SkillMeta
from open_claw.skill import Skill, ValidationError


@pytest.fixture()
def tmp_skill(tmp_path: Path) -> Path:
    skill_md = tmp_path / "SKILL.md"
    skill_md.write_text(
        textwrap.dedent("""\
            ---
            name: test-skill
            description: A test skill for unit tests
            version: "1.0.0"
            tags:
              - testing
            ---

            # Test Skill

            This skill is used for automated testing.
        """)
    )
    return tmp_path


def test_load_skill(tmp_skill: Path) -> None:
    skill = Skill.from_directory(tmp_skill)
    assert skill.meta.name == "test-skill"
    assert skill.meta.description == "A test skill for unit tests"
    assert skill.meta.version == "1.0.0"
    assert "testing" in skill.meta.tags


def test_validate_clean(tmp_skill: Path) -> None:
    skill = Skill.from_directory(tmp_skill)
    errors = skill.validate()
    assert errors == []


def test_validate_missing_skill_md(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError, match="SKILL.md not found"):
        Skill.from_directory(tmp_path)


def test_validate_empty_name(tmp_path: Path) -> None:
    (tmp_path / "SKILL.md").write_text("---\nname: ''\ndescription: ok\n---\n")
    skill = Skill.from_directory(tmp_path)
    errors = skill.validate()
    assert any("name" in e for e in errors)


def test_validate_long_description(tmp_path: Path) -> None:
    desc = "x" * 200
    (tmp_path / "SKILL.md").write_text(f"---\nname: ok-skill\ndescription: {desc}\n---\n")
    skill = Skill.from_directory(tmp_path)
    errors = skill.validate()
    assert any("160" in e for e in errors)


def test_validate_or_raise(tmp_path: Path) -> None:
    (tmp_path / "SKILL.md").write_text("---\nname: ''\ndescription: ''\n---\n")
    skill = Skill.from_directory(tmp_path)
    with pytest.raises(ValidationError):
        skill.validate_or_raise()


def test_schema_missing_fields() -> None:
    with pytest.raises(ValueError, match="Missing required fields"):
        SkillMeta.from_yaml("tags:\n  - foo\n")


def test_file_paths(tmp_skill: Path) -> None:
    (tmp_skill / "handler.py").write_text("print('hello')")
    skill = Skill.from_directory(tmp_skill)
    paths = skill.file_paths()
    assert "SKILL.md" in paths
    assert "handler.py" in paths
