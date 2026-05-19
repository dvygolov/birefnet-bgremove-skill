#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import json
import os
import site
import subprocess
import sys
import urllib.request
from pathlib import Path


MODEL_NAME = "birefnet-general"
SKILL_ROOT = Path(__file__).resolve().parent.parent
MODEL_DIR = SKILL_ROOT / "models"
MODEL_PATH = MODEL_DIR / "birefnet-general.onnx"
MODEL_URL = (
    "https://github.com/danielgatis/rembg/releases/download/v0.0.0/"
    "BiRefNet-general-epoch_244.onnx"
)
MODEL_MD5 = "7a35a0141cbbc80de11d9c9a28f52697"
PYTHON_DEPS = ("rembg", "onnxruntime")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Remove image background locally using BiRefNet via rembg."
    )
    parser.add_argument("--input", required=True, help="Input image path.")
    parser.add_argument("--output", required=True, help="Output PNG path.")
    parser.add_argument(
        "--json", action="store_true", help="Print JSON summary instead of plain text."
    )
    parser.add_argument(
        "--no-install",
        action="store_true",
        help="Fail instead of installing missing Python packages.",
    )
    parser.add_argument(
        "--no-download",
        action="store_true",
        help="Fail instead of downloading the BiRefNet model.",
    )
    return parser.parse_args()


def import_rembg(no_install: bool):
    try:
        from rembg import new_session, remove

        return new_session, remove
    except ModuleNotFoundError as exc:
        if no_install:
            raise SystemExit(
                "Missing Python package for rembg. Re-run without --no-install."
            ) from exc

    install_cmd = [sys.executable, "-m", "pip", "install"]
    if not in_virtualenv() and site.ENABLE_USER_SITE:
        install_cmd.append("--user")
    install_cmd.extend(PYTHON_DEPS)

    print("Installing missing Python dependencies: rembg onnxruntime", file=sys.stderr)
    subprocess.check_call(install_cmd)

    from rembg import new_session, remove

    return new_session, remove


def in_virtualenv() -> bool:
    return sys.prefix != getattr(sys, "base_prefix", sys.prefix)


def md5(path: Path) -> str:
    digest = hashlib.md5()
    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def download_model(no_download: bool) -> None:
    if (
        MODEL_PATH.exists()
        and MODEL_PATH.stat().st_size > 0
        and md5(MODEL_PATH) == MODEL_MD5
    ):
        return

    if no_download:
        raise SystemExit(f"BiRefNet model not found: {MODEL_PATH}")

    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    tmp_path = MODEL_PATH.with_suffix(".onnx.tmp")
    print(f"Downloading {MODEL_NAME} model to {MODEL_PATH}", file=sys.stderr)

    with urllib.request.urlopen(MODEL_URL) as response, tmp_path.open("wb") as output:
        total = int(response.headers.get("Content-Length") or 0)
        done = 0
        last_reported = -1
        while True:
            chunk = response.read(1024 * 1024)
            if not chunk:
                break
            output.write(chunk)
            done += len(chunk)
            if total:
                pct = int(done * 100 / total)
                if pct >= last_reported + 5:
                    print(f"Model download: {pct}%", file=sys.stderr)
                    last_reported = pct

    tmp_path.replace(MODEL_PATH)
    if md5(MODEL_PATH) != MODEL_MD5:
        MODEL_PATH.unlink(missing_ok=True)
        raise SystemExit("Downloaded BiRefNet model failed checksum verification.")


def main() -> int:
    args = parse_args()
    input_path = Path(args.input)
    output_path = Path(args.output)

    if not input_path.exists():
        raise SystemExit(f"Input file not found: {input_path}")

    new_session, remove = import_rembg(args.no_install)
    download_model(args.no_download)

    os.environ["U2NET_HOME"] = str(MODEL_DIR)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    session = new_session(MODEL_NAME)
    output_bytes = remove(input_path.read_bytes(), session=session)
    output_path.write_bytes(output_bytes)

    summary = {
        "ok": True,
        "model": MODEL_NAME,
        "input": str(input_path),
        "output": str(output_path),
    }
    if args.json:
        print(json.dumps(summary, ensure_ascii=True, indent=2))
    else:
        print(f"saved: {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
