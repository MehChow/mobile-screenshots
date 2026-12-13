"""Read-only host hints. No subprocesses, device calls, network requests or file writes."""
import argparse
import importlib.util
import json
import os
import platform
import shutil
import sys
from pathlib import Path


def inspect(root):
    if not root.is_dir():
        raise ValueError("Select an existing app directory")
    tags, notes = [], []
    package = root / "package.json"
    if package.is_file():
        try:
            obj = json.loads(package.read_text(encoding="utf-8-sig"))
            packages = set(obj.get("dependencies", {})) | set(obj.get("devDependencies", {}))
            tags.extend(name for name in ("expo", "react-native", "@capacitor/core") if name in packages)
        except (ValueError, TypeError, AttributeError, OSError):
            notes.append("Could not read package metadata. Inspect it manually.")
    if (root / "pubspec.yaml").is_file():
        tags.append("Dart / possible Flutter")
    if any((root / name).exists() for name in ("android", "gradlew", "gradlew.bat", "AndroidManifest.xml")):
        tags.append("Android project")
    if (root / "ios").is_dir() or any(root.glob("*.xcodeproj")) or any(root.glob("*.xcworkspace")):
        tags.append("Apple project")
    if not tags:
        notes.append("No stack recognized here. Check workspaces and nested app roots.")
    sdk = [Path(os.environ[key]) for key in ("ANDROID_HOME", "ANDROID_SDK_ROOT") if os.getenv(key)]
    if os.getenv("LOCALAPPDATA"):
        sdk.append(Path(os.environ["LOCALAPPDATA"]) / "Android" / "Sdk")
    sdk.extend([Path.home() / "Library/Android/sdk", Path.home() / "Android/Sdk"])
    tools = {}
    for name in "adb emulator java node npm pnpm yarn bun flutter dart xcrun xcodebuild pod agent-device maestro appium".split():
        found = shutil.which(name)
        if not found and name in ("adb", "emulator"):
            directory = "platform-tools" if name == "adb" else "emulator"
            for base in sdk:
                found = shutil.which(name, path=str(base / directory))
                if found:
                    break
        tools[name] = bool(found)
    try:
        disk = round(shutil.disk_usage(root).free / (1024 ** 3), 2)
    except OSError:
        disk = None
    return {"host": platform.system(), "python": platform.python_version(),
            "pillow_discoverable": importlib.util.find_spec("PIL") is not None,
            "stack_hints": tags, "project_disk_free_GiB": disk, "tools_discoverable": tools,
            "local_ios_simulator_host_candidate": sys.platform == "darwin",
            "unverified": ["versions and SDK compatibility", "build and app identity",
                           "device and driver", "test data", "rendering and connectivity"],
            "notes": notes}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, nargs="?", default=Path.cwd())
    try:
        print(json.dumps(inspect(parser.parse_args().root), indent=2))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
