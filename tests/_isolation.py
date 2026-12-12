"""Process-local test homes, read-only build fixtures and disposable projects."""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from contextlib import chdir
from functools import cache, partial
from pathlib import Path
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]


def scratch_dir() -> Path:
    temporary = tempfile.TemporaryDirectory(prefix="qiongli-tests-")
    unittest.addModuleCleanup(temporary.cleanup)
    return Path(temporary.name)


def isolate() -> None:
    """Use as a unittest setUpModule. The prior environment is restored on cleanup."""
    home = scratch_dir()
    allowed = {
        "PATH", "PATHEXT", "COMSPEC", "SYSTEMROOT", "WINDIR", "LANG", "LC_ALL",
        "TEMP", "TMP", "TMPDIR", "RUSTUP_TOOLCHAIN", "CARGO_NET_OFFLINE",
        "CARGO_BUILD_JOBS", "CARGO_TARGET_DIR", "SDKROOT", "DEVELOPER_DIR",
        "SSL_CERT_FILE", "SSL_CERT_DIR", "VIRTUAL_ENV", "PYTHONUTF8",
    }
    env = {key: value for key, value in os.environ.items() if key.upper() in allowed}
    for variable, directory in (("CARGO_HOME", ".cargo"), ("RUSTUP_HOME", ".rustup")):
        cache_dir = Path(os.getenv(variable, Path.home() / directory))
        if cache_dir.is_dir():
            env[variable] = str(cache_dir)
    env.update(
        HOME=str(home),
        USERPROFILE=str(home),
        QIONGLI_CONFIG_HOME=str(home / ".config/qiongli"),
        PYTHONDONTWRITEBYTECODE="1",
        PYTHONPATH=str(ROOT),
    )
    restore = patch.dict(os.environ, env, clear=True)
    restore.start()
    unittest.addModuleCleanup(restore.stop)
    unittest.enterModuleContext(chdir(home))


def isolate_provider() -> None:
    isolate()
    # The built-in provider allowlist drops PYTHONDONTWRITEBYTECODE.
    from bridges.command_runtime import current_python_command

    unittest.enterModuleContext(
        patch("bridges.mcp_connectors.current_python_command", partial(current_python_command, "-B"))
    )


def isolate_legacy_build() -> None:
    isolate()
    # The legacy builder looks only in packages/qiongli-lite-mcp/target.
    os.environ.pop("CARGO_TARGET_DIR", None)


@cache
def materialize(target: str) -> tuple[Path, subprocess.CompletedProcess[str]]:
    unittest.addModuleCleanup(materialize.cache_clear)
    root = scratch_dir()
    out = root / "dist-source"
    script = "materialize_distribution_payloads.py"
    if target in {"plugin", "next-plugin", "npm", "all"}:
        command = plugin_command(script, out)
    else:
        command = [sys.executable, str(ROOT / "scripts" / script)]
    result = subprocess.run(
        [*command, "--target", target, "--out", str(out), "--force"],
        cwd=root, capture_output=True, text=True, check=False,
    )
    return out, result


@cache
def lite_binary() -> Path:
    from tooling.scripts.build_lite_mcp import build_current_platform

    unittest.addModuleCleanup(lite_binary.cache_clear)
    return build_current_platform(ROOT, scratch_dir())


@cache
def installer_source() -> Path:
    """Legacy installation materializes files next to its script."""
    with patch.object(sys, "path", sys.path.copy()):
        from tooling.scripts.materialize_distribution_payloads import copy_source_tree

    unittest.addModuleCleanup(installer_source.cache_clear)
    source = scratch_dir() / "installer"
    copy_source_tree(ROOT, source)
    return source


def plugin_command(script: str, root: Path) -> list[str]:
    """Run a packaging CLI with the same real host binary for each disposable copy."""
    return [sys.executable, "-m", "tests._isolation", script, str(root.resolve()), str(lite_binary())]


if __name__ == "__main__":
    import runpy

    script, root, binary, *arguments = sys.argv[1:]
    # The CLIs import the builder under different names. Populate the
    # existing cache in the child only, leaving all packaging and checks intact.
    if script in {"materialize_distribution_payloads.py", "sync_npm_package_payload.py"}:
        from scripts.build_plugin_artifacts import _LITE_MCP_BINARY_CACHE
    elif script == "validate_marketplace_install.py":
        sys.path.insert(0, str(ROOT / "tooling/scripts"))
        from build_plugin_artifacts import _LITE_MCP_BINARY_CACHE
    else:
        raise ValueError(script)
    _LITE_MCP_BINARY_CACHE[root] = Path(binary)
    sys.argv = [str(ROOT / "scripts" / script), *arguments]
    run = subprocess.run

    def run_with_binary(command, *args, **kwargs):
        # The npm step starts a fresh interpreter in the staged tree.
        if command == [sys.executable, "scripts/sync_npm_package_payload.py"]:
            command = [sys.executable, "-m", "tests._isolation", "sync_npm_package_payload.py", root, binary]
        return run(command, *args, **kwargs)

    with patch.object(subprocess, "run", run_with_binary):
        runpy.run_path(sys.argv[0], run_name="__main__")
