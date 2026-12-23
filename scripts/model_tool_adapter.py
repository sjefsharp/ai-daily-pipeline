#!/usr/bin/env python3
"""Replaceable model-tool adapter (#89).

Wraps archi-cli 0.4.0 with a stable port interface for:
- read: model statistics, element/relationship listing, view inventory
- validate: structural integrity check
- render: view generation (read-only, does not mutate canonical model)
- capabilities: supported operations and tool version

All operations are read-only except explicit mutation entry points.
Rendering is proven non-mutating by comparing model hashes before/after.
"""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path


class ModelToolAdapter:
    """Replaceable adapter wrapping archi-cli 0.4.0.

    All methods return dicts with `ok`, `result`, `error`, `tool`, `version`.
    Raises nothing for unsupported operations; returns `ok: False` with error.
    """

    TOOL = "archi-cli"
    VERSION = "0.4.0"

    def __init__(self, model_path: Path):
        self.model_path = Path(model_path)
        self._model_hash_before: str | None = None

    # ------------------------------------------------------------------ read

    def read_stats(self) -> dict:
        """Return model statistics (elements, relationships, views)."""
        try:
            result = subprocess.run(
                ["archi", "--model", str(self.model_path), "stats"],
                text=True, capture_output=True, check=True,
            )
            return {"ok": True, "result": result.stdout, "tool": self.TOOL, "version": self.VERSION}
        except subprocess.CalledProcessError as exc:
            return {"ok": False, "error": exc.stderr or str(exc), "tool": self.TOOL, "version": self.VERSION}
        except FileNotFoundError:
            return {"ok": False, "error": "archi-cli not found", "tool": self.TOOL, "version": self.VERSION}

    def read_elements(self, type_filter: str | None = None) -> dict:
        """List elements, optionally filtered by type."""
        cmd = ["archi", "--model", str(self.model_path), "list"]
        if type_filter:
            cmd += ["--type", type_filter]
        try:
            result = subprocess.run(cmd, text=True, capture_output=True, check=True)
            return {"ok": True, "result": result.stdout, "tool": self.TOOL, "version": self.VERSION}
        except subprocess.CalledProcessError as exc:
            return {"ok": False, "error": exc.stderr or str(exc), "tool": self.TOOL, "version": self.VERSION}
        except FileNotFoundError:
            return {"ok": False, "error": "archi-cli not found", "tool": self.TOOL, "version": self.VERSION}

    def read_views(self) -> dict:
        """List views from model stats."""
        stats = self.read_stats()
        if not stats["ok"]:
            return stats
        # Parse view section from stats output
        lines = stats["result"].splitlines()
        in_views = False
        view_lines: list[str] = []
        for line in lines:
            if line.strip().startswith("Views:"):
                in_views = True
                continue
            if in_views:
                if line.strip() and not line[0].isspace():
                    break
                if line.strip():
                    view_lines.append(line.strip())
        return {"ok": True, "result": "\n".join(view_lines), "tool": self.TOOL, "version": self.VERSION}

    # ------------------------------------------------------------ validate

    def validate(self) -> dict:
        """Run structural integrity check."""
        try:
            result = subprocess.run(
                ["archi", "--model", str(self.model_path), "validate"],
                text=True, capture_output=True, check=True,
            )
            return {"ok": True, "result": result.stdout, "tool": self.TOOL, "version": self.VERSION}
        except subprocess.CalledProcessError as exc:
            return {"ok": False, "error": exc.stderr or str(exc), "tool": self.TOOL, "version": self.VERSION}
        except FileNotFoundError:
            return {"ok": False, "error": "archi-cli not found", "tool": self.TOOL, "version": self.VERSION}

    # ------------------------------------------------------------- render

    def render(self, out_dir: Path = Path("views")) -> dict:
        """Render views to output directory. Read-only: does not mutate model.

        Proves non-mutation by comparing model file hash before and after.
        Uses render_views_en.py to ensure English output.
        Only passes --check when output directory already exists, so rendering
        into a new directory works without pre-existing artifacts.
        """
        hash_before = self._hash_model()
        if hash_before is None:
            return {
                "ok": False,
                "error": f"Model file not found or unreadable: {self.model_path}",
                "tool": self.TOOL,
                "version": self.VERSION,
            }
        cmd = [
            "python3",
            "scripts/render_views_en.py",
            "--model",
            str(self.model_path),
            "--out",
            str(out_dir),
        ]
        if out_dir.exists():
            cmd.append("--check")
        try:
            result = subprocess.run(
                cmd,
                text=True, capture_output=True,
            )
        except FileNotFoundError:
            return {"ok": False, "error": "render_views_en.py not found", "tool": self.TOOL, "version": self.VERSION}

        if result.returncode != 0:
            return {
                "ok": False,
                "error": result.stderr or result.stdout or "render failed",
                "tool": self.TOOL,
                "version": self.VERSION,
            }

        # Prove rendering is non-mutating
        hash_after = self._hash_model()
        if hash_after is None or hash_after != hash_before:
            return {
                "ok": False,
                "error": "Rendering mutated canonical model content (hash changed)",
                "tool": self.TOOL,
                "version": self.VERSION,
            }

        return {
            "ok": True,
            "result": result.stdout,
            "tool": self.TOOL,
            "version": self.VERSION,
            "model_unchanged": True,
        }

    # ---------------------------------------------------------- capabilities

    def capabilities(self) -> dict:
        """Report supported operations and tool version."""
        return {
            "ok": True,
            "result": {
                "tool": self.TOOL,
                "version": self.VERSION,
                "operations": [
                    "read_stats", "read_elements", "read_views",
                    "validate", "render", "capabilities",
                ],
                "read_only_by_default": True,
                "mutation_entry_points": [],
                "render_proves_non_mutation": True,
            },
            "tool": self.TOOL,
            "version": self.VERSION,
        }

    # ------------------------------------------------------------------ util

    def _hash_model(self) -> str | None:
        try:
            h = hashlib.sha256()
            with open(self.model_path, "rb") as f:
                for chunk in iter(lambda: f.read(8192), b""):
                    h.update(chunk)
            return h.hexdigest()
        except (FileNotFoundError, OSError) as exc:
            return None


class SubstituteAdapter(ModelToolAdapter):
    """Substitute fixture adapter for migration limit testing.

    Reports same interface but all operations fail with 'not implemented'
    to demonstrate migration path and limits when replacing archi-cli.
    """

    TOOL = "substitute-fixture"
    VERSION = "0.0.0-fixture"

    def capabilities(self) -> dict:
        return {
            "ok": True,
            "result": {
                "tool": self.TOOL,
                "version": self.VERSION,
                "operations": [],
                "read_only_by_default": True,
                "mutation_entry_points": [],
                "render_proves_non_mutation": False,
                "migration_limit": "substitute adapter does not implement any archi-cli operation; full replacement requires port implementation",
            },
            "tool": self.TOOL,
            "version": self.VERSION,
        }

    def read_stats(self) -> dict:
        return {"ok": False, "error": "not implemented in substitute adapter", "tool": self.TOOL, "version": self.VERSION}

    def read_elements(self, type_filter: str | None = None) -> dict:
        return {"ok": False, "error": "not implemented in substitute adapter", "tool": self.TOOL, "version": self.VERSION}

    def read_views(self) -> dict:
        return {"ok": False, "error": "not implemented in substitute adapter", "tool": self.TOOL, "version": self.VERSION}

    def validate(self) -> dict:
        return {"ok": False, "error": "not implemented in substitute adapter", "tool": self.TOOL, "version": self.VERSION}

    def render(self, out_dir: Path = Path("views")) -> dict:
        return {"ok": False, "error": "not implemented in substitute adapter", "tool": self.TOOL, "version": self.VERSION}


def main() -> int:
    model = Path("model/architecture.archimate")
    if not model.exists():
        print(f"Model not found: {model}", file=sys.stderr)
        return 1

    adapter = ModelToolAdapter(model)

    exit_code = 0

    print("=== Capabilities ===")
    print(json.dumps(adapter.capabilities()["result"], indent=2))

    print("\n=== Read stats ===")
    stats = adapter.read_stats()
    if stats["ok"]:
        print(stats["result"])
    else:
        print(stats["error"], file=sys.stderr)
        exit_code = 1

    print("\n=== Validate ===")
    val = adapter.validate()
    if val["ok"]:
        print(val["result"])
    else:
        print(val["error"], file=sys.stderr)
        exit_code = 1

    print("\n=== Render (non-mutation proof) ===")
    render = adapter.render()
    if render["ok"]:
        print(render["result"])
        print(f"Model unchanged: {render.get('model_unchanged')}")
    else:
        print(render["error"], file=sys.stderr)
        exit_code = 1

    print("\n=== Substitute adapter (migration limits) ===")
    sub = SubstituteAdapter(model)
    sub_caps = sub.capabilities()["result"]
    print(f"Migration limit: {sub_caps['migration_limit']}")

    return exit_code


if __name__ == "__main__":
    sys.exit(main())