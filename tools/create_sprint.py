#!/usr/bin/env python3
"""Create sprint files from a template.

Usage example:
    python tools/create_sprint.py 0 --title "Sprint 000: Implement create_sprint.py" --version 0.1 --force
"""
from __future__ import annotations

import argparse
import logging
from datetime import date
from pathlib import Path
from string import Template
from typing import Dict


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments.

    Returns:
        argparse.Namespace: Parsed arguments.
    """
    parser = argparse.ArgumentParser(description="Create a sprint file from a template")
    parser.add_argument("sprint_number", type=int, help="Sprint number (e.g. 0 -> Sprint-000)")
    parser.add_argument("--title", required=True, help="Sprint title")
    parser.add_argument("--version", default="0.1", help="Sprint version")
    parser.add_argument("--template", default="docs/SprintTemplate.md", help="Path to sprint template")
    parser.add_argument("--outdir", default="docs/sprints", help="Output directory for sprint files")
    parser.add_argument("--force", action="store_true", help="Overwrite existing file")
    parser.add_argument("--log-level", default="INFO", help="Logging level")
    return parser.parse_args()


def setup_logging(level: str) -> None:
    """Configure logging.

    Args:
        level: Logging level name.
    """
    logging.basicConfig(level=getattr(logging, level.upper(), logging.INFO),
                        format="%(asctime)s %(levelname)-8s %(message)s")


def load_template(path: Path) -> str:
    """Load template text from file.

    Args:
        path: Path to template file.

    Returns:
        The template text.

    Raises:
        FileNotFoundError: If template does not exist.
    """
    if not path.exists():
        raise FileNotFoundError(f"Template not found: {path}")
    return path.read_text(encoding="utf-8")


def render_template(template_text: str, mapping: Dict[str, str]) -> str:
    """Render a template using string.Template.safe_substitute.

    Args:
        template_text: Raw template text.
        mapping: Mapping of variables to substitute.

    Returns:
        The rendered text.
    """
    tpl = Template(template_text)
    return tpl.safe_substitute(mapping)


def write_sprint_file(out_path: Path, content: str, force: bool = False) -> None:
    """Write the sprint file to disk.

    Args:
        out_path: Destination file path.
        content: File content.
        force: Overwrite if exists.

    Raises:
        FileExistsError: If the file exists and force is False.
    """
    out_path.parent.mkdir(parents=True, exist_ok=True)
    if out_path.exists() and not force:
        raise FileExistsError(f"Destination exists: {out_path}. Use --force to overwrite.")
    out_path.write_text(content, encoding="utf-8")


def sprint_id_from_number(number: int) -> str:
    """Format sprint id from integer (e.g. 0 -> Sprint-000)."""
    return f"Sprint-{number:03d}"


def build_mapping(sprint_id: str, title: str, version: str) -> Dict[str, str]:
    """Create substitution mapping for the template."""
    return {
        "SPRINT_ID": sprint_id,
        "SPRINT_TITLE": title,
        "DATE": date.today().isoformat(),
        "VERSION": version,
    }


def main() -> None:
    """Entry point for the create_sprint script.

    The script follows the project's coding standards: uses argparse, pathlib, logging,
    type hints and explicit error handling. No printing to stdout.
    """
    args = parse_args()
    setup_logging(args.log_level)
    logger = logging.getLogger(__name__)

    sprint_id = sprint_id_from_number(args.sprint_number)
    out_filename = f"{sprint_id}.md"
    out_path = Path(args.outdir) / out_filename

    try:
        template_text = load_template(Path(args.template))
    except Exception as exc:
        logger.error("Failed to load template: %s", exc)
        raise

    mapping = build_mapping(sprint_id, args.title, args.version)
    rendered = render_template(template_text, mapping)

    try:
        write_sprint_file(out_path, rendered, force=args.force)
        logger.info("Wrote sprint file: %s", out_path)
    except FileExistsError as exc:
        logger.error(str(exc))
        raise
    except Exception as exc:
        logger.exception("Unexpected error writing sprint file: %s", exc)
        raise


if __name__ == "__main__":
    main()
