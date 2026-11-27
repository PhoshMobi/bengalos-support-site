"""
Copyright (c) 2026 Phosh.mobi e.V.

Benerate BengalOS device installation guides
"""

from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path
from typing import Any

from jinja2 import Environment, FileSystemLoader, StrictUndefined

PROJECT_ROOT = Path(__file__).resolve().parent
TEMPLATE_ROOT = PROJECT_ROOT / "templates" / "install"


def define_env(env: Any) -> None:
    template_env = Environment(
        loader=FileSystemLoader(str(TEMPLATE_ROOT)),
        autoescape=False,
        undefined=StrictUndefined,
        keep_trailing_newline=True,
    )
    variables = env.variables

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
