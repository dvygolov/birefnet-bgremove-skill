---
name: birefnet-bgremove
description: 'Remove image backgrounds locally with BiRefNet/rembg for portraits, logos, product photos, avatars, and transparent PNG output. Use when Codex needs to cut out a subject, make a transparent background, or batch/process local image files without paid background-removal web services.'

---

# BiRefNet Background Remove

Use this skill for repeatable local background removal through the bundled Python wrapper.

Default rule:
- Prefer `scripts/bgremove.py`.
- Always use `birefnet-general`.
- Do not switch to other rembg models unless the user explicitly asks.
- Do not rely on the global rembg model cache; this skill uses its own `models/` directory.

## Requirements

- Python 3 available as `python`, `python3`, `py -3`, or through `BGREMOVE_PYTHON`.
- Internet access on first run, unless dependencies and the model are already present.

Expected model path relative to the skill root:

```text
<skill_root>\models\birefnet-general.onnx
```

The wrapper installs missing Python dependencies (`rembg`, `onnxruntime`) and downloads the model into `models/` on first run. It sets `U2NET_HOME` to that local folder before calling `rembg`.

## Main workflow

1. Take an input image path.
2. Save to an explicit output path when the user cares about the filename.
3. Call `scripts/bgremove.py` directly, or use `scripts/bgremove.cmd` on Windows and `scripts/bgremove.sh` on macOS/Linux.
4. Return the saved PNG path.

## Usage

Windows:

```powershell
& "<skill_root>/scripts/bgremove.cmd" `
  --input "C:/Tmp/ava.png" `
  --output "C:/Tmp/ava_transparent.png"
```

macOS/Linux:

```bash
sh "<skill_root>/scripts/bgremove.sh" \
  --input "/tmp/ava.png" \
  --output "/tmp/ava_transparent.png"
```

Machine-readable output:

```powershell
python "<skill_root>/scripts/bgremove.py" `
  --input "C:/Tmp/logo.png" `
  --output "C:/Tmp/logo_transparent.png" `
  --json
```

Portable direct Python usage:

```powershell
python "<skill_root>/scripts/bgremove.py" --input "in.png" --output "out.png"
```

## Notes

- Output should usually be PNG.
- Processing is local-only after the first dependency/model download.
- For logos and avatars, `birefnet-general` is the default.
- The model file lives next to the skill, not in the global user cache.
- `scripts/bgremove.cmd` auto-detects Python in this order: `BGREMOVE_PYTHON`, `py -3`, then `python`.
- `scripts/bgremove.sh` auto-detects Python in this order: `BGREMOVE_PYTHON`, `python3`, then `python`.
- Use `--no-install` or `--no-download` when running in locked-down environments and failing fast is preferable.

