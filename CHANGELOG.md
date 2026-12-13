# Changelog

## [1.1.1] - 2026-12-14

- Calibrate bezier curves and leaf speeds across all 19 Hyprland `animations/*.lua` presets to ensure smoother acceleration/deceleration and consistent `fadeIn`/`fadeOut` ordering relative to window/layer transitions.
- Tighten `qml/Motion.qml` preset micro/standard/expressive durations, `springOvershoot`, `liquidMoveDuration`, and `liquidStretchMax` to match the calibrated compositor presets.
- Add `test_presets_curve_and_timing_invariants` in `tests/test_refinement.py` validating bezier bounds, leaf completeness, and fade/window timing invariants across all 19 presets.

## Preview refresh — 2026-11-04

- Replace all 19 recordings, GIF previews and posters with new terminal-only motion demonstrations; add matching WebM files and gallery playback sources.
- Keep each video at most 12 seconds, 1440 pixels wide and 60 FPS, with no audio or source metadata.
- Record the next style while background workers convert and save completed clips; use a five-second launcher countdown, exact preset filenames and safe replacement backups.
- Add offline regressions for capture/conversion overlap and validated atomic exports.

## [1.1.0] - 2026-10-11

- Transactional selector, serialized atomic updates and rollback on rejected compositor reloads; full 19-preset DaemonOS provider, intensity and reduced-motion support.
- Clean current release files and retire workstation captures. Existing public history is preserved. Future commits use a GitHub noreply address; CI checks current release payloads.
- See docs/RELEASE-PRIVACY.md for scope and limitations. Sample artwork illustrates the design, rather than proving a live runtime result.

All notable changes to `omarchy-motion-presets` will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-09-08

### Added
- Initial clean public release for Omarchy 4.0.2 / Arch Linux.
- 19 verified Hyprland animation presets preserved as individual, modular Lua configuration files.
- Non-destructive installer that never overwrites active user animation configurations.
- Tested selector utility `omarchy-animation-style` with reduced-motion and intensity support.
- Comprehensive safe user installer script (`install.sh`) supporting `--dry-run`.
- Full security exclusions, sanitized configurations, and complete documentation.
