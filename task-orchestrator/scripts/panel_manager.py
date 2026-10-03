#!/usr/bin/env python3
"""Compatibility wrapper for legacy expert-panel callers.

New runs use contrast_manager with contrast_mode=expert_perspective. Existing
panel state is never migrated or rewritten by this wrapper.
"""

from __future__ import annotations

import sys
from pathlib import Path

SCRIPT_ROOT = Path(__file__).resolve().parent
if str(SCRIPT_ROOT) not in sys.path:
    sys.path.insert(0, str(SCRIPT_ROOT))

from contrast_manager import (  # noqa: F401
    create_contrast,
    finish_contrast,
    record_conflicts,
    record_position,
    verify_sealed_positions,
)


def create_panel(panel_id, brief, state=None, run_id=None):
    return create_contrast("expert_perspective", brief, panel_id=panel_id, state=state, run_id=run_id,
                           three_position_authorized=False)


def finish_panel(run_id, state=None):
    return finish_contrast(run_id, state)
