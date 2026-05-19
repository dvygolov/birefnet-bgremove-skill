# BiRefNet Background Remove Skill

Codex skill for local background removal with `rembg` and the `birefnet-general` model.

The skill is designed to be self-contained:

- installs missing Python packages on first run;
- downloads the BiRefNet ONNX model on first run;
- stores the model inside `birefnet-bgremove/models/`;
- works on Windows, macOS, and Linux with Python 3.

## Usage

Windows:

```powershell
.\birefnet-bgremove\scripts\bgremove.cmd --input image.jpg --output image_transparent.png
```

macOS/Linux:

```bash
sh ./birefnet-bgremove/scripts/bgremove.sh --input image.jpg --output image_transparent.png
```

Portable Python:

```bash
python birefnet-bgremove/scripts/bgremove.py --input image.jpg --output image_transparent.png
```

For machine-readable output, add `--json`.

## Notes

The model is intentionally not committed because it is about 1 GB. The script downloads it from the official `danielgatis/rembg` release used by `rembg` for `birefnet-general`.
