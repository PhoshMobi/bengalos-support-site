"""
Copyright (c) 2026 Phosh.mobi e.V.

Benerate BengalOS device installation guides
"""

from __future__ import annotations

import re

from collections.abc import Mapping
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

from jinja2 import Environment, FileSystemLoader, StrictUndefined

PROJECT_ROOT = Path(__file__).resolve().parent
TEMPLATE_ROOT = PROJECT_ROOT / "templates" / "install"

PEERTUBE_ID_PATTERN = re.compile(r"^[A-Za-z0-9_-]+$")


def getconf(data, key):
    """Get data from zensical's config object"""
    if key in dir(data):
        return data.__dict__[key]
    else:
        return {}

def _peertube_embed_markdown(video_id: str, instance: str) -> str:
    """Return the Markdown marker for mkdocs-video plugin."""
    video_id = video_id.strip()
    if not PEERTUBE_ID_PATTERN.fullmatch(video_id):
        raise ValueError(
            "PeerTube video ID must contain only letters, digits, '-' or '_' "
            "(pass the video UUID/short ID, not a watch or embed URL)."
        )

    parsed = urlsplit(instance.strip())
    try:
        parsed.port
    except ValueError as error:
        raise ValueError("PeerTube instance has an invalid port") from error

    if (
            parsed.scheme != "https"
            or not parsed.hostname
            or parsed.username is not None
            or parsed.password is not None
            or parsed.path not in ("", "/")
            or parsed.query
            or parsed.fragment
    ):
        raise ValueError(
            "PeerTube instance must be a plain HTTPS origin, for example "
            "https://peertube.debian.social"
        )

    origin = f"https://{parsed.netloc}"
    embed_url = f"{origin}/videos/embed/{video_id}"

    # type:video provided by mkdocs-video plugin:
    return f"![type:video]({embed_url})"


def define_env(env: Any) -> None:
    template_env = Environment(
        loader=FileSystemLoader(str(TEMPLATE_ROOT)),
        autoescape=False,
        undefined=StrictUndefined,
        keep_trailing_newline=True,
    )
    variables = env.variables
    project_config = getconf(env, "conf")
    project_extra = env.conf.get("extra", {})
    bengalos_config = project_extra.get("bengalos")
    peertub_instance = None
    if bengalos_config:
        peertube_instance = bengalos_config[0].get("peertube_instance")

    @env.macro
    def bengalos_installation_guide(device_id: str) -> str:
        """Render the matching BengalOS installation recipe for a device."""

        config = {
            "updated_abl_via_lvfs": False,
            "tauchgang_url": "https://gitlab.nura.eco/tauchgang/u-boot/-/artifacts",
            "amd64_image_url": "https://bengalos.phosh.mobi/images/roaming/x86-64/qemu/latest.qcow2.xz",
            "sdm670_image_url": "https://bengalos.phosh.mobi/images/roaming/arm64/sdm670/latest.img.xz",
            "sdm845_image_url": "https://bengalos.phosh.mobi/images/roaming/arm64/sdm845/latest.img.xz",
        }
        config = config | variables[device_id]

        recipe = config['bengalos']['recipe']
        device = {
            'display_name': f"{config['manufacturer']} {config['model']}",
            'codename': f"{config['codename']}",
        }

        template = template_env.get_template(f"{recipe}.md.j2")
        context = {
            "device": device,
            "config": config,
        }
        return template.render(**context).strip()

    @env.macro
    def peertube(video_id: str, instance: str | None = None) -> str:
        """Embed a PeerTube video

         Example: {{ peertube("VIDEO_UUID") }}
         An optional second argument overrides the peertube instance.
         """
        return _peertube_embed_markdown(
            video_id, instance if instance is not None else peertube_instance)
