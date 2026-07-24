import platform

import pytest

if platform.system() != "Darwin":
    pytest.skip("MacOSAIModelMonitor requires macOS kqueue.", allow_module_level=True)

from pathlib import Path
from tempfile import TemporaryDirectory

from Platform.event import EventCategory, PlatformEvent
from Platform.macOS.ai_monitor import MacOSAIModelMonitor


def _manifest(root: Path, model: str, tag: str) -> Path:
    path = root / "registry.ollama.ai" / "library" / model / tag
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("{}")
    return path


def test_ai_monitor_normalizes_local_model_inventory_change() -> None:
    with TemporaryDirectory() as directory:
        root = Path(directory)
        _manifest(root, "gemma3", "4b")
        monitor = MacOSAIModelMonitor(manifest_root=root)
        monitor._models = monitor._discover_models()
        received = []
        unsubscribe = monitor.subscribe(received.append)

        _manifest(root, "qwen2.5", "3b")
        monitor._handle_store_change(
            PlatformEvent(source="macOS.kqueue", category=EventCategory.FILE, type="filesystem.directory_changed")
        )

        unsubscribe()
        assert len(received) == 1
        assert received[0].category is EventCategory.AI
        assert received[0].type == "ai.models_changed"
        assert received[0].payload["provider"] == "ollama"
        assert received[0].payload["added_models"] == ["qwen2.5:3b"]
        assert received[0].payload["models"] == ["gemma3:4b", "qwen2.5:3b"]
