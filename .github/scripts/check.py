"""Check every blueprint folder. Runs inside the image of .github/Dockerfile."""

import asyncio
import sys
import tempfile
from pathlib import Path
from urllib.parse import quote

from homeassistant import loader
from homeassistant.components.automation.config import (
    AUTOMATION_BLUEPRINT_SCHEMA,
    async_validate_config_item,
)
from homeassistant.components.blueprint.models import Blueprint, BlueprintInputs
from homeassistant.core import HomeAssistant
from homeassistant.helpers import condition, trigger
from homeassistant.util.yaml import load_yaml_dict

ROOT = Path(__file__).resolve().parents[2]
BASE_URL = "https://github.com/EmTeedee/hass-blueprints/blob/main"
IMPORT_URL = "https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url="


async def check(hass: HomeAssistant, folder: Path) -> list[str]:
    """Return what is wrong with one blueprint folder."""
    files = sorted(folder.glob("*.yaml"))
    if len(files) != 1:
        return [f"expected one YAML file, found {len(files)}"]
    path = files[0]
    errors = []

    data = load_yaml_dict(str(path))
    blueprint = Blueprint(
        data, schema=AUTOMATION_BLUEPRINT_SCHEMA, expected_domain="automation"
    )
    errors += blueprint.validate() or []

    url = f"{BASE_URL}/{folder.name}/{path.name}"
    if blueprint.metadata.get("source_url") != url:
        errors.append(f"source_url must be {url}")
    readme = folder / "README.md"
    if not readme.is_file():
        errors.append("README.md is missing")
    elif IMPORT_URL + quote(url, safe="") not in readme.read_text(encoding="utf-8"):
        errors.append("README.md has no import button for this blueprint")
    if f"]({folder.name}/)" not in (ROOT / "README.md").read_text(encoding="utf-8"):
        errors.append("not listed in the top-level README.md")

    sample = ROOT / ".github" / "test-inputs" / f"{folder.name}.yaml"
    if not sample.is_file():
        return [*errors, f"{sample.relative_to(ROOT)} is missing"]
    values = load_yaml_dict(str(sample))
    if unknown := set(values) - set(blueprint.inputs):
        errors.append(f"test inputs the blueprint does not have: {sorted(unknown)}")

    inputs = BlueprintInputs(
        blueprint, {"use_blueprint": {"path": path.name, "input": values}}
    )
    inputs.validate()
    config = await async_validate_config_item(
        hass, folder.name, {"alias": folder.name, **inputs.async_substitute()}
    )
    if config is None or config.validation_error:
        errors.append(config.validation_error if config else "invalid automation")
    return errors


async def main() -> int:
    hass = HomeAssistant(tempfile.mkdtemp())
    loader.async_setup(hass)
    await trigger.async_setup(hass)
    await condition.async_setup(hass)
    folders = sorted(
        p for p in ROOT.iterdir() if p.is_dir() and not p.name.startswith(".")
    )
    failed = False
    for folder in folders:
        try:
            errors = await check(hass, folder)
        except Exception as err:  # report it and check the other blueprints
            errors = [f"{type(err).__name__}: {err}"]
        failed = failed or bool(errors)
        print(f"{'FAIL' if errors else 'ok  '} {folder.name}")
        for error in errors:
            print(f"       {error}")
    await hass.async_stop(force=True)
    return 1 if failed or not folders else 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
