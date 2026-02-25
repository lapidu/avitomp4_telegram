# CLAUDE.md — AI Assistant Guide for avitomp4_telegram

## Project Overview

A minimal Bash utility that monitors a directory for AVI video files, converts them to MP4 using ffmpeg, sends the result to a Telegram chat via Bot API, and deletes both the source and temporary files.

## Repository Structure

```
avitomp4_telegram/
├── avitomp4_telegram.sh   # Main (and only) executable script
└── README.md              # Project documentation (written in German)
```

## Technology Stack

- **Language:** Bash
- **Dependencies:** `ffmpeg`, `curl` (both must be installed and in `PATH`)
- **External API:** Telegram Bot API (`https://api.telegram.org/`)

No package manager, no build system, no test framework.

## Script Logic (`avitomp4_telegram.sh`)

The script executes a fixed, linear pipeline:

1. `cd` into the configured AVI watch directory
2. Find the most recently modified file via `ls -Art | tail -n 1`
3. Exit early if no file is found
4. Run `ffmpeg` to convert the file to `/tmp/video.mp4` (H.264, baseline profile, ultrafast preset)
5. Delete the original AVI file
6. `curl` POST the MP4 to the Telegram Bot API (`sendVideo`)
7. Delete `/tmp/video.mp4`

## Required Configuration (Hardcoded — Must Be Edited)

The script contains three placeholders that must be replaced before use:

| Placeholder | Location | Description |
|---|---|---|
| `/path/to/avi` | Line 3 | Absolute path to the directory containing AVI files |
| `<BOT_TOKEN>` | Line 19 | Telegram Bot API token |
| `<CHAT_ID>` | Line 19 | Telegram chat or group ID for delivery |

There is no external config file or environment variable support.

## Running the Script

```bash
bash avitomp4_telegram.sh
```

The script is designed to be invoked by an external scheduler (e.g., cron, systemd timer, or inotifywait) rather than run as a daemon.

## Known Issues and Limitations

- **Line 10 (`echo $recfilefaukenstr`):** References an undefined variable — appears to be a debugging leftover or typo; it will print an empty line.
- **`eval` on line 14:** Used to execute the ffmpeg command string. Filenames with spaces or special characters in the watch directory will break the command.
- **Fixed output path `/tmp/video.mp4`:** Concurrent invocations will collide.
- **No success check:** ffmpeg exit code is not verified before sending via Telegram.
- **No file type validation:** Any file in the directory (not just AVI) will be processed.
- **Credentials in source:** Bot token and chat ID are embedded directly in the script.

## Development Conventions

- The entire codebase is a single 21-line shell script — keep changes minimal and focused.
- Comments in the script are written in German; maintain that convention if adding inline comments.
- Do not introduce external config files, environment variables, or additional scripts unless the user explicitly requests a refactor.
- Do not add features beyond what is asked; this is intentionally a simple utility.

## No Tests

There is no test suite. Manual testing requires:
- A configured AVI watch directory with a sample `.avi` file
- A valid Telegram Bot token and chat ID
- `ffmpeg` and `curl` installed

## Git

- Remote: `http://local_proxy@127.0.0.1:31635/git/lapidu/avitomp4_telegram`
- Default branch: `master`
- Development branch for AI sessions: `claude/claude-md-mm1ricx3pdhs2gnb-K3hOQ`
