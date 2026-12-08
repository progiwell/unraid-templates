"""Validation tests for Unraid Community Applications templates."""

from __future__ import annotations

import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
CA_PROFILE_PATH = ROOT_DIR / "ca_profile.xml"
TEMPLATES_DIR = ROOT_DIR / "templates"

REQUIRED_CONTAINER_TAGS = (
    "Name",
    "Repository",
    "Registry",
    "Network",
    "Shell",
    "Privileged",
    "Support",
    "Project",
    "Overview",
    "Description",
    "Category",
    "WebUI",
    "TemplateURL",
    "Icon",
)

REQUIRED_CONFIG_ATTRS = (
    "Name",
    "Target",
    "Default",
    "Mode",
    "Description",
    "Type",
    "Display",
    "Required",
    "Mask",
)


class TestUnraidTemplates(unittest.TestCase):
    """Validate Unraid CA profile, container templates, defaults, and hygiene."""

    def test_repo_has_license_and_ca_profile(self) -> None:
        self.assertTrue((ROOT_DIR / "LICENSE").is_file())
        self.assertTrue((ROOT_DIR / "VERSION").is_file())
        self.assertTrue(CA_PROFILE_PATH.is_file())

        root = ET.parse(CA_PROFILE_PATH).getroot()
        self.assertEqual(root.tag, "Maintainer")
        profile_text = (root.findtext("Profile") or "").strip()
        self.assertGreater(len(profile_text), 10)
        icon_url = (root.findtext("Icon") or "").strip()
        self.assertTrue(icon_url.startswith("https://"))
        self.assertTrue((root.findtext("WebPage") or "").startswith("https://"))
        self.assertTrue((root.findtext("DonateLink") or "").startswith("https://"))

    def test_container_templates_have_required_tags_and_configs(self) -> None:
        template_files = sorted(TEMPLATES_DIR.glob("*.xml"))
        self.assertTrue(template_files, "Expected at least one template in templates/")

        for template_path in template_files:
            with self.subTest(template=template_path.name):
                root = ET.parse(template_path).getroot()
                self.assertEqual(root.tag, "Container")
                self.assertEqual(root.attrib.get("version"), "2")

                for tag in REQUIRED_CONTAINER_TAGS:
                    val = (root.findtext(tag) or "").strip()
                    self.assertTrue(
                        val, f"Missing or empty <{tag}> in {template_path.name}"
                    )

                configs = root.findall("Config")
                self.assertTrue(
                    configs, f"Expected <Config> entries in {template_path.name}"
                )
                for cfg in configs:
                    for attr in REQUIRED_CONFIG_ATTRS:
                        self.assertIn(
                            attr,
                            cfg.attrib,
                            f"Missing {attr} on Config in {template_path.name}",
                        )

    def test_debrid_hub_template_defaults_and_secret_masks(self) -> None:
        debrid_path = TEMPLATES_DIR / "debrid-hub.xml"
        root = ET.parse(debrid_path).getroot()

        self.assertEqual(root.findtext("Name"), "debrid-hub")
        self.assertEqual(
            root.findtext("Repository"), "ghcr.io/progiwell/debrid-hub:latest"
        )
        self.assertEqual(root.findtext("Shell"), "sh")
        self.assertEqual(root.findtext("WebUI"), "http://[IP]:[PORT:8080]/settings")

        by_target = {cfg.attrib["Target"]: cfg for cfg in root.findall("Config")}
        self.assertEqual(by_target["8080"].attrib["Default"], "38415")
        self.assertEqual(by_target["8080"].attrib["Type"], "Port")
        self.assertEqual(
            by_target["/downloads"].attrib["Default"], "/mnt/user/data/downloads"
        )
        self.assertEqual(
            by_target["/config"].attrib["Default"], "/mnt/user/appdata/debrid-hub"
        )
        self.assertEqual(by_target["PUID"].attrib["Default"], "99")
        self.assertEqual(by_target["PGID"].attrib["Default"], "100")
        self.assertEqual(by_target["UMASK"].attrib["Default"], "002")
        self.assertEqual(by_target["API_AUTH_KEY"].attrib["Mask"], "true")
        self.assertEqual(by_target["RD_API_KEY"].attrib["Mask"], "true")

    def test_no_forbidden_opsec_or_copy_terms(self) -> None:
        pattern = re.compile(
            r"(ahlun4211|castiwell|/Users/|100\.64\.|\bvps\b|ad-free|without ads)",
            re.IGNORECASE,
        )
        ignored_dirs = {
            ".git",
            ".ruff_cache",
            "__pycache__",
            ".pytest_cache",
            ".worktrees",
        }
        this_file = Path(__file__).resolve()
        for path in sorted(ROOT_DIR.rglob("*")):
            if not path.is_file() or any(d in path.parts for d in ignored_dirs):
                continue
            if path.resolve() == this_file:
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            self.assertIsNone(
                pattern.search(text),
                f"Forbidden term found in {path.relative_to(ROOT_DIR)}",
            )


if __name__ == "__main__":
    unittest.main()
