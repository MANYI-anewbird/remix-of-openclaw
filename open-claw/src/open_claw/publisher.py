from __future__ import annotations

import os

import httpx

from open_claw.skill import Skill

CLAWHUB_API_URL = os.environ.get("CLAWHUB_API_URL", "https://api.clawhub.com")


class PublishError(Exception):
    pass


def publish(skill: Skill, api_key: str | None = None) -> str:
    skill.validate_or_raise()
    key = api_key or os.environ.get("CLAWHUB_API_KEY")
    if not key:
        raise PublishError(
            "No API key provided. Set CLAWHUB_API_KEY or pass api_key argument."
        )

    files = skill.file_paths()
    payload = {
        "name": skill.meta.name,
        "description": skill.meta.description,
        "version": skill.meta.version,
        "tags": skill.meta.tags,
        "files": files,
        "readme": skill.readme_text,
    }

    response = httpx.post(
        f"{CLAWHUB_API_URL}/v1/skills/publish",
        json=payload,
        headers={"Authorization": f"Bearer {key}"},
        timeout=30,
    )
    if response.status_code != 200:
        raise PublishError(
            f"Publish failed ({response.status_code}): {response.text}"
        )
    return response.json().get("url", "")
