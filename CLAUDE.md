# Historically Feral production instructions

Read [AGENTS.md](AGENTS.md), [production guide](for-chatgpt/README.md), and [studio upgrade plan](studio/UPGRADE.md) before work. Use only the approved her/him Pocket TTS voice references, original theme, comic style and host art. Verify claims against at least two reliable sources; distinguish disputed claims. Never upload, reschedule, delete or edit existing posts without explicit owner authorization. Never publish test renders. Do not expose private information or credentials. Use free tools unless approved. Run local tests and report actual results; do not claim untested features work.

Use [Studio commands and tests](studio/README.md) and [verified implementation status](studio/STATUS.md). For long-form videos use both approved hosts and the illustrated or live host rig. Read tools/README.md and run studio/check_approved_cast.py on a private output directory before rendering. Do not use the retired voices. Run `python3 -m unittest discover -s studio -v` before committing.

For the approved illustrated VTuber hosts, use `HF_HOST_STYLE=artwork` with smooth optical-flow interpolation, 30 fps full-HD masters, and the tested approved voices. Do not revert to threshold pose swaps. Use the private preview to check mouth and reaction motion before rendering; the optional live rig remains available for independent gestures.
