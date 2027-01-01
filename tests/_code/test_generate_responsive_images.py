#!/usr/bin/env python3
"""Regression tests for the responsive WebP build and post-specific tools."""

from __future__ import annotations

import importlib.util
import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "_code" / "py" / "generate_responsive_images.py"
SPEC = importlib.util.spec_from_file_location("generate_responsive_images", SCRIPT)
assert SPEC and SPEC.loader
generator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(generator)


class ImageLibraryTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary_directory.name)
        self.source_root = self.root / "img"
        self.output_root = self.source_root / "generated" / "responsive"
        self.manifest_path = self.root / "_data" / "responsive_images.json"
        (self.root / "_posts" / "AI").mkdir(parents=True)
        self.source_root.mkdir()
        self.manifest_path.parent.mkdir()

        for name, value in {
            "ROOT": self.root,
            "SOURCE_ROOT": self.source_root,
            "PUBLIC_SOURCE_ROOTS": (self.source_root, self.root / "RPG"),
            "OUTPUT_ROOT": self.output_root,
            "MANIFEST_PATH": self.manifest_path,
            "POSTS_ROOT": self.root / "_posts",
        }.items():
            patcher = patch.object(generator, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)
        self.addCleanup(self.temporary_directory.cleanup)


class IncrementalPostImageTests(ImageLibraryTestCase):
    def setUp(self) -> None:
        super().setUp()
        self.managed_source = self.source_root / "managed.webp"
        self.missing_source = self.source_root / "missing.webp"
        self.managed_source.write_bytes(b"managed-webp-fixture")
        self.missing_source.write_bytes(b"missing-webp-fixture")

        (self.root / "_posts" / "AI" / "2026-08-01-managed.md").write_text(
            '---\nimage: "/img/managed.webp"\n---\n', encoding="utf-8"
        )
        (self.root / "_posts" / "AI" / "2026-08-02-missing.md").write_text(
            "---\nimage: /img/missing.webp\n---\n", encoding="utf-8"
        )

        self.manifest = {
            "schema_version": 1,
            "target_widths": list(generator.TARGET_WIDTHS),
            "quality": generator.WEBP_QUALITY,
            "images": {
                "/img/managed.webp": {
                    "src": "/img/managed.webp",
                    "width": 320,
                    "height": 180,
                    "source_sha256": generator.sha256(self.managed_source),
                    "variants": [
                        {
                            "path": "/img/managed.webp",
                            "width": 320,
                            "height": 180,
                        }
                    ],
                }
            },
        }
        self.manifest_path.write_text(json.dumps(self.manifest), encoding="utf-8")

    def test_only_missing_post_image_requires_generation(self) -> None:
        sources = generator.post_image_sources()
        self.assertEqual(sources, [self.managed_source.resolve(), self.missing_source.resolve()])

        pending = generator.post_images_requiring_ensure(self.manifest)
        self.assertEqual(pending, [self.missing_source.resolve()])

    def test_ensure_builds_only_missing_image_and_preserves_manifest(self) -> None:
        built_sources: list[Path] = []

        def fake_manifest_entry(source: Path) -> dict:
            built_sources.append(source)
            return {
                "src": "/img/missing.webp",
                "width": 640,
                "height": 360,
                "source_sha256": generator.sha256(source),
                "variants": [
                    {
                        "path": "/img/missing.webp",
                        "width": 640,
                        "height": 360,
                    }
                ],
            }

        with patch.object(generator, "image_manifest_entry", side_effect=fake_manifest_entry):
            generated = generator.ensure_post_images("cwebp")

        self.assertEqual(generated, 1)
        self.assertEqual(built_sources, [self.missing_source.resolve()])
        saved = json.loads(self.manifest_path.read_text(encoding="utf-8"))
        self.assertIn("/img/managed.webp", saved["images"])
        self.assertIn("/img/missing.webp", saved["images"])

    def test_changed_source_requires_regeneration(self) -> None:
        self.managed_source.write_bytes(b"changed-managed-webp-fixture")

        pending = generator.post_images_requiring_ensure(self.manifest)

        self.assertEqual(
            pending,
            [self.managed_source.resolve(), self.missing_source.resolve()],
        )

    def test_missing_generated_variant_requires_regeneration(self) -> None:
        variant = self.output_root / "managed--480w.webp"
        self.manifest["images"]["/img/managed.webp"]["variants"] = [
            {
                "path": "/img/generated/responsive/managed--480w.webp",
                "width": 480,
                "height": 270,
            },
            {
                "path": "/img/managed.webp",
                "width": 640,
                "height": 360,
            },
        ]
        self.assertFalse(variant.exists())

        pending = generator.post_images_requiring_ensure(self.manifest)

        self.assertEqual(
            pending,
            [self.managed_source.resolve(), self.missing_source.resolve()],
        )


class LibrarySyncTests(ImageLibraryTestCase):
    def setUp(self) -> None:
        super().setUp()
        self.cwebp = shutil.which("cwebp")
        if not self.cwebp:
            self.skipTest("WebP integration tests require cwebp")
        self.original = self.source_root / "unlisted image.webp"
        self.small = self.root / "RPG" / "icons" / "small.webp"
        self.small.parent.mkdir(parents=True)
        self.save(self.original, 803)
        self.save(self.small, 32)
        self.first = generator.variant_path(self.original, 480)
        self.second = generator.variant_path(self.original, 768)

    def save(self, file, width, color="red"):
        generator.pillow_modules().new("RGB", (width, 151), color).save(file, "WEBP")

    def sync(self):
        expected = generator.expected_manifest()
        count = generator.sync_library(expected, self.cwebp)
        self.assertEqual(generator.validate_manifest(expected), [])
        return count

    def test_scans_both_roots_without_upscaling_or_recursive_generation(self):
        original = self.original.read_bytes()
        self.assertEqual(self.sync(), 2)
        self.assertEqual(self.original.read_bytes(), original)
        self.assertEqual(generator.dimensions(self.first), (480, 91))
        self.assertEqual(generator.dimensions(self.second), (768, 145))
        images = generator.load_manifest()["images"]
        self.assertEqual(set(images), {"/img/unlisted image.webp", "/RPG/icons/small.webp"})
        self.assertEqual(len(images["/RPG/icons/small.webp"]["variants"]), 1)
        with patch.object(generator, "write_manifest") as write:
            self.assertEqual(generator.sync_library(generator.expected_manifest(), None), 0)
            write.assert_not_called()

    def test_missing_broken_or_wrong_size_repairs_only_that_file(self):
        self.sync()
        for invalid in (None, b"corrupt webp", self.small.read_bytes()):
            if invalid is None:
                self.first.unlink()
            else:
                self.first.write_bytes(invalid)
            self.assertTrue(generator.validate_manifest(generator.expected_manifest()))
            with patch.object(generator, "make_variant", wraps=generator.make_variant) as make:
                self.assertEqual(self.sync(), 1)
                self.assertEqual(make.call_args.args[2], self.first)

    def test_replacement_with_same_dimensions_reencodes_then_removal_drops_entry(self):
        self.sync()
        previous = self.first.read_bytes()
        self.save(self.original, 803, "blue")
        self.assertEqual(self.sync(), 2)
        self.assertNotEqual(previous, self.first.read_bytes())
        self.original.unlink()
        self.assertEqual(self.sync(), 0)
        self.assertEqual(list(generator.load_manifest()["images"]), ["/RPG/icons/small.webp"])

    def test_rebuilds_incomplete_metadata_and_follows_width_and_quality_changes(self):
        self.sync()
        manifest = generator.load_manifest()
        manifest["images"]["/img/unlisted image.webp"]["variants"] = []
        generator.write_manifest(manifest)
        self.assertEqual(self.sync(), 0)
        with patch.object(generator, "TARGET_WIDTHS", (320, 480)):
            self.assertEqual(self.sync(), 1)
            self.assertEqual(generator.load_manifest()["target_widths"], [320, 480])
        with patch.object(generator, "WEBP_QUALITY", 77):
            self.assertEqual(self.sync(), 2)
            self.assertEqual(generator.load_manifest()["quality"], 77)

    def test_unreadable_manifest_is_recovered_from_originals(self):
        self.manifest_path.write_text("{", encoding="utf-8")
        self.assertEqual(self.sync(), 2)

    def test_failed_encoder_preserves_previous_manifest_and_valid_file(self):
        self.sync()
        old = self.manifest_path.read_bytes(), self.first.read_bytes()
        self.save(self.original, 803, "blue")
        with self.assertRaisesRegex(RuntimeError, "cwebp"):
            generator.sync_library(generator.expected_manifest(), None)
        with patch.object(generator.subprocess, "run", side_effect=subprocess.CalledProcessError(1, "cwebp")):
            with self.assertRaises(subprocess.CalledProcessError):
                self.sync()
        self.assertEqual(old, (self.manifest_path.read_bytes(), self.first.read_bytes()))


class WorkflowTests(unittest.TestCase):
    def test_build_and_serve_prepare_images_before_jekyll(self):
        for target in ("build", "serve"):
            commands = subprocess.check_output(
                ["make", "-n", target], cwd=ROOT, text=True
            )
            self.assertLess(commands.index(" --ensure"), commands.index(" --check"))
            self.assertLess(commands.index(" --check-post-images"), commands.index("bundle exec jekyll"))

    def test_workflows_prepare_the_whole_library_before_jekyll(self):
        action = ".github/actions/responsive-images"
        self.assertIn("make responsive-images", (ROOT / action / "action.yml").read_text())
        for workflow_name in ("deploy.yml", "indieweb-sync.yml"):
            workflow = (ROOT / ".github" / "workflows" / workflow_name).read_text()
            self.assertLess(workflow.index("uses: ./" + action), workflow.index("bundle exec jekyll"))

    def test_only_successful_main_deployments_can_save_generated_files(self):
        workflow = (ROOT / ".github/workflows/deploy.yml").read_text()
        read_only, writer = workflow.split("\n  sync-images:\n")
        self.assertNotIn("contents: write", read_only)
        self.assertIn("needs: [build, deploy]", writer)
        self.assertIn("github.ref == 'refs/heads/main'", writer)
        self.assertIn("needs.build.outputs.images_changed == 'true'", writer)
        self.assertIn("contents: write", writer)
        self.assertIn("actions: write", writer)


if __name__ == "__main__":
    unittest.main()
