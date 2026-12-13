# Environment and platform checks

Run the local, read-only host probe in [tools](tools.md) when helpful. Its findings are hints. It deliberately leaves device selection, version compatibility and build identity unverified. Inspect manifests and actual project scripts before invoking any command. Use project-pinned versions and available CLI or MCP capabilities. Report each necessary dependency as verified, missing, incompatible or unverified with evidence. Omit irrelevant alternatives.

1. Resolve project or monorepo app root, framework, lockfile, supported host OS, SDK constraints, package manager, build variant, expected app ID, dev server, test driver, writable output directory and space. Compare actual runtime and tool versions against this project's requirements. Check for installs in SDK directories and shell-specific PATH entries before declaring tools missing.
2. Prefer the user's named target. If ambiguous, present only feasible options, such as a connected phone or existing simulator. Explain any download, disk, permissions or user interaction needed for a new target. Install or change configuration only within authorization, then repeat the failed check. Never install every candidate tool.
3. Use the repository's device protocol. With agent-device follow its applicable help and project rules for opening the verified development app. Do not probe a personal foreground app. With a driver that supports device selection, pin one authorized device for every action. A tool appearing on PATH does not establish device readiness. Confirm model, OS, lock state, app identity, usable test data, actual viewport and stable rendering on the selected target. Avoid logging device IDs or personal data in public reports.

## Android

Use Android platform tools or the project's Android driver. For an ADB-based workflow resolve adb from PATH or the SDK. If permitted, inspect authorized targets with `adb devices -l`. Distinguish offline, unauthorized, ambiguous and absent targets. Wireless pairing and connection ports may differ and change after reconnect. Keep pairing codes out of files and command history. Ask the user for device-side authorization when needed. For an emulator verify the chosen AVD, system image, emulator availability and completed boot. Use an existing isolated AVD if possible.

Resolve application ID including flavor suffix from project and build metadata. On a selected device use scoped checks such as `adb -s SERIAL shell dumpsys package APP_ID` for the exact installed ID and debuggable flag. Confirm the selected build before launch and the foreground package before capture. If an installation could replace a user's regular app or clear data, stop and find a separate development identity. Prefer project-supported, non-destructive build commands. Inspect scripts for clean prebuild or reset steps.

## iOS

For local Simulator use a macOS host with active Xcode developer tools, a compatible installed runtime and a bootable target. When permitted, inspect available simulators with `xcrun simctl list devices available`. Pin the UDID rather than an ambiguous booted target. Verify the built product's bundle ID, configuration and sandbox, then verify the installed app, for example with `xcrun simctl get_app_container UDID BUNDLE_ID app`. A physical device needs an authorized device driver, signing, trust and developer access. Simulator commands do not drive physical phones. On unsupported hosts offer a connected Mac-based runner if available, or complete the inventory and report the blocker.

## Frameworks and connectivity

- Expo or React Native — inspect app config, native variants, SDK and lockfile. Verify the intended dev client, Metro root, port and a known build marker. A Metro status response alone cannot identify the bundle. For a VPN on Android prefer a scoped reverse mapping to a local server when supported. Check existing mappings, use a free port, record ownership, and remove only your own mapping. Leave the VPN and firewall intact. Prefer a dev build over a generic host when identity or native modules matter.
- Flutter — inspect pubspec, pinned SDK or FVM, flavors, entry points, test bindings and integration tests. Confirm device and build flavor. Account for infinite progress animations when waiting for idle.
- Native — reuse existing instrumentation, Compose or Espresso test identifiers, XCTest launch arguments or accessibility identifiers. Verify build scheme, flavor, seed controls and platform-specific permissions.
- Other stacks — use their documented build and automation entry points. If no safe driver is available, provide a plan and the concrete missing capability. Never claim platform support from host detection alone.

Check the selected automation path end to end with one safe app state when capture is authorized. For diagnosis only, report untested items without launching an unrequested workflow.
