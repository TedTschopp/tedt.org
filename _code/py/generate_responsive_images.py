#!/usr/bin/env python3
"""Build deterministic responsive WebP image sets for the Jekyll site.

The original public files under ``img/`` and ``RPG/`` are always retained and remain the canonical
``src`` fallback. Smaller variants are written beneath
``img/generated/responsive/`` and their intrinsic dimensions are recorded in
``_data/responsive_images.json`` for Liquid templates and the content filter.

Requirements: Pillow with WebP support, plus ``cwebp`` when encoding variants.

Usage:
  python3 _code/py/generate_responsive_images.py --ensure
  python3 _code/py/generate_responsive_images.py --check
  python3 _code/py/generate_responsive_images.py --check-post-images
  python3 _code/py/generate_responsive_images.py --ensure-post-images
  python3 _code/py/generate_responsive_images.py  # re-encode every variant
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from functools import lru_cache
from pathlib import Path
from urllib.parse import unquote, urlparse


ROOT = Path(__file__).resolve().parents[2]
SOURCE_ROOT = ROOT / "img"
PUBLIC_SOURCE_ROOTS = (SOURCE_ROOT, ROOT / "RPG")
OUTPUT_ROOT = SOURCE_ROOT / "generated" / "responsive"
MANIFEST_PATH = ROOT / "_data" / "responsive_images.json"
POSTS_ROOT = ROOT / "_posts"
TARGET_WIDTHS = (480, 768, 1200, 1456)
WEBP_QUALITY = 82
SITE_HOSTS = {"tedt.org", "www.tedt.org"}
IMAGE_FIELD = re.compile(r"^image:\s*(.*?)\s*$")
IMAGE_PATH_FIELD = re.compile(r"^\s+path:\s*(.*?)\s*$")


@lru_cache(maxsize=1)
def pillow_modules():
    """Load Pillow only for commands that inspect or generate image data."""
    try:
        from PIL import Image, features
    except ImportError as error:
        raise RuntimeError(
            "Pillow is required; install _code/py/requirements.txt"
        ) from error
    if not features.check("webp"):
        raise RuntimeError("Pillow does not have WebP support")
    return Image


def source_images() -> list[Path]:
    """Return public WebP sources, excluding this script's generated output."""
    paths = (
        path
        for source_root in PUBLIC_SOURCE_ROOTS
        for path in source_root.rglob("*.webp")
        if OUTPUT_ROOT not in path.parents
    )
    return sorted(paths, key=lambda path: path.as_posix().casefold())


def url_for(path: Path) -> str:
    return "/" + path.resolve().relative_to(ROOT.resolve()).as_posix()


def variant_path(source: Path, width: int) -> Path:
    relative = (
        source.relative_to(SOURCE_ROOT)
        if SOURCE_ROOT in source.parents
        else source.relative_to(ROOT)
    )
    return OUTPUT_ROOT / relative.parent / f"{relative.stem}--{width}w.webp"


def dimensions(path: Path) -> tuple[int, int]:
    Image = pillow_modules()
    with Image.open(path) as image:
        if image.format != "WEBP":
            raise ValueError(f"expected WebP data: {path}")
        return image.width, image.height


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def make_variant(cwebp: str, source: Path, destination: Path, width: int, height: int) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(
        prefix=f".{destination.stem}-", suffix=".webp", dir=destination.parent, delete=False
    ) as temporary:
        temporary_path = Path(temporary.name)
    try:
        subprocess.run(
            [
                cwebp,
                "-quiet",
                "-q",
                str(WEBP_QUALITY),
                "-m",
                "6",
                "-exact",
                "-resize",
                str(width),
                "0",
                str(source),
                "-o",
                str(temporary_path),
            ],
            check=True,
        )
        actual = dimensions(temporary_path)
        if actual != (width, height):
            raise RuntimeError(
                f"unexpected dimensions for {destination}: {actual}; expected {(width, height)}"
            )
        temporary_path.chmod(0o644)
        temporary_path.replace(destination)
    finally:
        temporary_path.unlink(missing_ok=True)


def image_manifest_entry(source: Path) -> dict:
    """Derive the complete candidate list from the original, never the old manifest."""
    source_width, source_height = dimensions(source)
    candidates: list[dict[str, int | str]] = []

    for target_width in TARGET_WIDTHS:
        if target_width >= source_width:
            continue
        target = variant_path(source, target_width)
        # When one resize dimension is zero, cwebp preserves aspect ratio
        # and rounds the inferred dimension upward to a whole pixel.
        target_height = (source_height * target_width + source_width - 1) // source_width
        candidates.append(
            {"path": url_for(target), "width": target_width, "height": target_height}
        )

    # The untouched source is the largest candidate and the durable fallback.
    candidates.append(
        {"path": url_for(source), "width": source_width, "height": source_height}
    )
    return {
        "src": url_for(source),
        "width": source_width,
        "height": source_height,
        "source_sha256": sha256(source),
        "variants": candidates,
    }


def empty_manifest() -> dict:
    return {
        "schema_version": 1,
        "target_widths": list(TARGET_WIDTHS),
        "quality": WEBP_QUALITY,
        "images": {},
    }


def expected_manifest() -> dict:
    manifest = empty_manifest()
    for source in source_images():
        entry = image_manifest_entry(source)
        manifest["images"][entry["src"]] = entry
    return manifest


def scalar_value(raw_value: str) -> str:
    """Return a simple YAML scalar used by image front matter."""
    value = raw_value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
        return value[1:-1]
    return value.split(" #", 1)[0].strip()


def post_image_value(post: Path) -> str | None:
    """Read a string image or image.path value from a post's front matter."""
    lines = post.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return None

    image_mapping = False
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if image_mapping:
            path_match = IMAGE_PATH_FIELD.match(line)
            if path_match:
                return scalar_value(path_match.group(1)) or None
            if line and not line[0].isspace():
                image_mapping = False
        match = IMAGE_FIELD.match(line)
        if not match:
            continue
        value = scalar_value(match.group(1))
        if value:
            return value
        image_mapping = True
    return None


def source_for_image_value(value: str) -> Path | None:
    """Resolve a local post image value to its source file."""
    parsed = urlparse(value)
    if parsed.scheme or parsed.netloc:
        if parsed.scheme not in {"http", "https"} or parsed.hostname not in SITE_HOSTS:
            return None
        image_path = parsed.path
    else:
        image_path = value.split("?", 1)[0].split("#", 1)[0]
    if not image_path.lower().endswith(".webp"):
        return None

    source = (ROOT / unquote(image_path).lstrip("/")).resolve()
    public_roots = tuple(root.resolve() for root in PUBLIC_SOURCE_ROOTS)
    if not any(source == root or root in source.parents for root in public_roots):
        return None
    if OUTPUT_ROOT.resolve() in source.parents:
        return None
    if not source.is_file():
        raise FileNotFoundError(f"post image source does not exist: {url_for(source)}")
    return source


def post_image_sources() -> list[Path]:
    """Return unique local WebP sources explicitly referenced by posts."""
    sources: dict[str, Path] = {}
    if not POSTS_ROOT.is_dir():
        return []
    for post in sorted(POSTS_ROOT.rglob("*.md")):
        value = post_image_value(post)
        if not value:
            continue
        source = source_for_image_value(value)
        if source:
            sources[url_for(source)] = source
    return [sources[url] for url in sorted(sources, key=str.casefold)]


def load_manifest() -> dict:
    """Load the existing manifest without recomputing the full image library."""
    if not MANIFEST_PATH.is_file():
        return empty_manifest()
    data = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("images"), dict):
        raise ValueError("invalid responsive image manifest")
    return data


def write_manifest(manifest: dict) -> None:
    """Publish the complete manifest only after all required encodes succeed."""
    MANIFEST_PATH.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(
        dir=MANIFEST_PATH.parent, prefix=".responsive-", delete=False
    ) as temporary:
        path = Path(temporary.name)
    try:
        path.write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        path.chmod(0o644)
        path.replace(MANIFEST_PATH)
    finally:
        path.unlink(missing_ok=True)


def variant_error(variant: dict) -> str | None:
    path = ROOT / variant["path"].lstrip("/")
    if not path.is_file():
        return f"missing variant: {variant['path']}"
    try:
        actual = dimensions(path)
    except (OSError, ValueError, SyntaxError):
        return f"unreadable variant: {variant['path']}"
    if actual != (variant["width"], variant["height"]):
        return f"incorrect variant dimensions: {variant['path']}"
    return None


def generate_variants(entry: dict, cwebp: str | None, *, force: bool) -> int:
    """Only use paths freshly derived from a source under a public root."""
    source = ROOT / entry["src"].lstrip("/")
    count = 0
    for variant in entry["variants"][:-1]:
        if not force and variant_error(variant) is None:
            continue
        if not cwebp:
            raise RuntimeError(f"install cwebp to generate {variant['path']}")
        width = variant["width"]
        make_variant(cwebp, source, variant_path(source, width), width, variant["height"])
        count += 1
    return count


def sync_library(expected: dict, cwebp: str | None, *, force: bool = False) -> int:
    """Reconcile the entire library while retaining valid, unchanged variants."""
    try:
        previous = load_manifest()
    except ValueError:
        # No reliable source hashes remain. Rebuild from originals.
        previous = empty_manifest()
        force = True

    force = force or previous.get("quality") != expected["quality"]
    generated = 0
    for key, entry in expected["images"].items():
        old = previous["images"].get(key)
        changed = not isinstance(old, dict) or old.get("source_sha256") != entry["source_sha256"]
        generated += generate_variants(entry, cwebp, force=force or changed)
    if force or previous != expected or not MANIFEST_PATH.is_file():
        write_manifest(expected)
    return generated


def post_images_requiring_ensure(manifest: dict | None = None) -> list[Path]:
    """Find post images with missing, stale, or incomplete manifest entries."""
    current = manifest if manifest is not None else load_manifest()
    images = current.get("images", {})
    pending: list[Path] = []
    for source in post_image_sources():
        metadata = images.get(url_for(source))
        if not metadata or metadata.get("source_sha256") != sha256(source):
            pending.append(source)
            continue
        variants = metadata.get("variants", [])[:-1]
        if any(not (ROOT / variant["path"].lstrip("/")).is_file() for variant in variants):
            pending.append(source)
    return pending


def ensure_post_images(cwebp: str) -> int:
    """Generate only missing or stale responsive assets referenced by posts."""
    manifest = load_manifest()
    pending = post_images_requiring_ensure(manifest)
    if not pending:
        return 0

    images = manifest.setdefault("images", {})
    for source in pending:
        entry = image_manifest_entry(source)
        generate_variants(entry, cwebp, force=True)
        images[entry["src"]] = entry
    manifest["schema_version"] = 1
    manifest["target_widths"] = list(TARGET_WIDTHS)
    manifest["quality"] = WEBP_QUALITY
    write_manifest(manifest)
    return len(pending)


def validate_manifest(expected: dict) -> list[str]:
    errors: list[str] = []
    if not MANIFEST_PATH.exists():
        return [f"missing manifest: {MANIFEST_PATH.relative_to(ROOT)}"]
    try:
        current = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        return [f"invalid manifest: {error}"]
    if current != expected:
        errors.append("manifest is stale; run the generator")

    for image in expected["images"].values():
        for variant in image["variants"][:-1]:
            error = variant_error(variant)
            if error:
                errors.append(error)
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--ensure", action="store_true", help="repair the full library and synchronize the manifest"
    )
    mode.add_argument(
        "--check", action="store_true", help="validate the manifest and generated files"
    )
    mode.add_argument(
        "--check-post-images",
        action="store_true",
        help="validate only responsive assets explicitly referenced by posts",
    )
    mode.add_argument(
        "--ensure-post-images",
        action="store_true",
        help="generate only missing or stale responsive assets referenced by posts",
    )
    args = parser.parse_args()

    try:
        if args.check_post_images:
            pending = post_images_requiring_ensure()
            if pending:
                for source in pending:
                    print(f"ERROR: post image needs responsive variants: {url_for(source)}", file=sys.stderr)
                return 1
            print(f"OK: {len(post_image_sources())} post WebP sources are managed")
            return 0

        if args.ensure_post_images:
            pending = post_images_requiring_ensure()
            if not pending:
                print(f"OK: {len(post_image_sources())} post WebP sources are already managed")
                return 0
            cwebp = shutil.which("cwebp")
            if not cwebp:
                print("ERROR: cwebp is not installed or not on PATH", file=sys.stderr)
                return 1
            pillow_modules()
            generated = ensure_post_images(cwebp)
            print(f"Ensured responsive variants for {generated} post image source(s)")
            return 0

        expected = expected_manifest()
        if args.check:
            errors = validate_manifest(expected)
            for error in errors:
                print(f"ERROR: {error}", file=sys.stderr)
            if errors:
                return 1
            variants = sum(len(image["variants"]) - 1 for image in expected["images"].values())
            print(f"OK: {len(expected['images'])} WebP sources and {variants} generated variants")
            return 0

        generated = sync_library(expected, shutil.which("cwebp"), force=not args.ensure)
        print(f"Synced {len(expected['images'])} WebP sources; generated {generated} variants.")
        return 0
    except (OSError, RuntimeError, ValueError, subprocess.CalledProcessError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
