# Recorded showcases

The gallery contains 19 terminal-only previews captured on November 4, 2026. Every preset uses the same sequence: launch a signal display, open Neovim and CMatrix, tile windows, float and resize a terminal, move it to another workspace, switch between workspaces and close windows. Each installed animation style is applied before its own take.

- `assets/showcase/<preset>.mp4`: silent H.264, 1440 pixels wide, 60 FPS, at most 12 seconds, with fast-start playback.
- `assets/showcase/<preset>.webm`: matching silent VP9 video.
- `assets/showcase/previews/<preset>.gif`: 480-pixel, 12 FPS excerpt for README previews.
- `assets/showcase/previews/<preset>.jpg`: poster from the new recording.
- `index.html`: gallery with playback controls, WebM and MP4 sources, no autoplay.

## Re-recording

Install Python 3, foot, Neovim, CMatrix, GPU Screen Recorder, FFmpeg and the Omarchy motion CLI/shell on a Hyprland desktop with Lua dispatchers. Run `./bin/record-showcase` only when ready. It starts detached with a five-second grace period. Keep the keyboard and mouse idle during capture.

The next preset records while up to two background conversion workers process completed takes. FFmpeg uses two threads per conversion at lower scheduling priority. Each validated MP4/WebM pair is copied immediately, with an atomic replacement and a backup of the previous output. `--jobs 1` reduces conversion load. `--foreground` keeps the launcher attached; `--only tokyo cosmic` records selected styles.

MP4 copies go to `~/Videos/Omarchy Motion Presets/`; MP4/WebM release copies go to this checkout's `assets/showcase/`. Filenames are the exact preset names. Runtime logs, private raw captures, recovery configuration and original-media backups stay in `~/Work/motion-preset-preview/`, outside the public checkout. `OMARCHY_MOTION_WORKDIR` and `OMARCHY_MOTION_REPO` override these locations.

Progress: `~/Work/motion-preset-preview/latest.log`. If conversion is interrupted after capture completes, run `./bin/record-showcase --encode-run PATH_TO_RUN`. After a forced process kill or power loss, use `./bin/record-showcase --recover PATH_TO_RUN` to restore the saved original desktop state.

## Review and release

Only owned terminals are used on empty workspaces. Workspace/window checks and compositor events reject unexpected windows, workspace changes and overlays. The desktop status bar is cropped from exports; audio and source metadata are removed. Original configuration files and state are restored after capture. Private raw recordings include the uncropped bar and must remain outside the public repository.

The refreshed clips were checked for full-stream decoding, duration, dimensions and absent audio, with contact-sheet visual review across the sequence. MP4, WebM, GIF and JPEG hashes are recorded in `tools/approved-preview-media.json`. New recordings are not automatically approved or uploaded: review them before refreshing the approval file and run `python3 tools/release_privacy_check.py` before publication.
