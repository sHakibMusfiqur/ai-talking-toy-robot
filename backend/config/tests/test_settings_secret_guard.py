"""Production secret safety: config.settings must fail closed when a
deployment lacks DJANGO_SECRET_KEY - whether DJANGO_DEBUG is explicitly
disabled or accidentally omitted (deployment mode comes from DJANGO_DEPLOYED,
which backend/Dockerfile bakes into every image run) - instead of booting on
the insecure development fallback. Local development (DJANGO_DEBUG unset or
true) and the test suite keep using the fallback as before.

Subprocess-based (same pattern as conversations/tests/test_audio_upload.py)
so each case boots settings with a controlled environment. No .env values
are read, printed, or asserted here.
"""

import os
import subprocess
import sys
from pathlib import Path

_BACKEND_DIR = Path(__file__).resolve().parents[2]
_DEV_FALLBACK = "insecure-development-only-set-dj-secret-key"
_CONTROLLED_KEYS = (
    "DJANGO_SECRET_KEY",
    "DJANGO_DEBUG",
    "DJANGO_DEPLOYED",
    "DJANGO_SETTINGS_MODULE",
)


def _boot_settings(extra_env, import_pytest=False):
    """Import config.settings in a clean subprocess with env overrides."""
    env = {
        key: value
        for key, value in os.environ.items()
        if key not in _CONTROLLED_KEYS
    }
    env.update(extra_env)
    code = ("import pytest;" if import_pytest else "") + "import config.settings"
    return subprocess.run(
        [sys.executable, "-c", code],
        cwd=str(_BACKEND_DIR),
        env=env,
        capture_output=True,
        text=True,
        timeout=120,
    )


def test_production_without_secret_key_fails_closed():
    result = _boot_settings({"DJANGO_DEBUG": "false"})
    assert result.returncode != 0, "must not start without a production secret"
    combined = result.stdout + result.stderr
    assert "ImproperlyConfigured" in combined
    assert "DJANGO_SECRET_KEY" in combined
    assert "insecure development fallback" in combined
    # The configuration error must not leak any secret material.
    assert _DEV_FALLBACK not in combined


def test_production_missing_debug_flag_fails_closed():
    """The reported gap: a deployment (DJANGO_DEPLOYED=1, as the backend
    image sets it) that accidentally omits DJANGO_DEBUG must still refuse
    the development fallback."""
    result = _boot_settings({"DJANGO_DEPLOYED": "1"})
    assert result.returncode != 0, "deployment without a secret must not start"
    combined = result.stdout + result.stderr
    assert "ImproperlyConfigured" in combined
    assert "DJANGO_SECRET_KEY" in combined
    assert "insecure development fallback" in combined
    assert _DEV_FALLBACK not in combined


def test_deployed_process_with_configured_secret_starts():
    result = _boot_settings(
        {"DJANGO_DEPLOYED": "1", "DJANGO_SECRET_KEY": "unit-test-only-fake-key"}
    )
    assert result.returncode == 0, result.stderr


def test_production_with_configured_secret_starts():
    result = _boot_settings(
        {"DJANGO_DEBUG": "false", "DJANGO_SECRET_KEY": "unit-test-only-fake-key"}
    )
    assert result.returncode == 0, result.stderr


def test_local_dev_without_debug_or_secret_starts():
    """Documented host workflow: manage.py check/migrate/runserver with no env."""
    result = _boot_settings({})
    assert result.returncode == 0, result.stderr


def test_local_dev_debug_true_without_secret_starts():
    """Documented local panel viewing: DJANGO_DEBUG=true runserver, no key."""
    result = _boot_settings({"DJANGO_DEBUG": "true"})
    assert result.returncode == 0, result.stderr


def test_test_runs_may_keep_dev_fallback_with_debug_disabled():
    """The pytest suite is exempt so CI exporting DJANGO_DEBUG=false still runs."""
    result = _boot_settings({"DJANGO_DEBUG": "false"}, import_pytest=True)
    assert result.returncode == 0, result.stderr


def test_backend_image_flags_every_run_as_deployment():
    """Contract pin: every run of the backend image is deployment-mode, so
    the image itself can never boot on the development fallback key."""
    dockerfile = _BACKEND_DIR / "Dockerfile"
    content = dockerfile.read_text(encoding="utf-8")
    assert "ENV DJANGO_DEPLOYED=1" in content
