"""Run the image commit job against a private, temporary file-based remote."""

import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[2] / "_code/responsive_images_git.sh"


class ImageCommitTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        self.repo = root / "checkout"
        self.repo.mkdir()
        self.remote = root / "upstream.git"
        self.output = root / "output"
        self.dispatch = root / "dispatch"
        gh = root / "gh"
        gh.write_text('#!/bin/sh\nprintf "%s\\n" "$@" >> "$RUNNER_TEMP/dispatch"\n')
        gh.chmod(0o755)
        self.env = dict(
            os.environ, PATH=f"{root}:{os.environ['PATH']}", GITHUB_REF="refs/heads/main",
            GITHUB_EVENT_NAME="push", GITHUB_OUTPUT=str(self.output), RUNNER_TEMP=str(root),
            GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", GIT_ALLOW_PROTOCOL="file",
        )
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "Local test")
        self.git("config", "user.email", "test@example.org")
        self.git("init", "-q", "--bare", "-b", "main", str(self.remote))
        self.git("remote", "add", "origin", str(self.remote))
        self.image = Path("img/generated/responsive/section/header image--480w.webp")
        self.manifest = Path("_data/responsive_images.json")
        (self.repo / self.image).parent.mkdir(parents=True)
        (self.repo / self.manifest).parent.mkdir()
        (self.repo / self.manifest).write_text('{"images": {}}')
        (self.repo / "other.md").write_text("original")
        self.git("add", ".")
        self.git("commit", "-qm", "fixture")
        self.git("push", "-q", "origin", "main")
        self.env["GITHUB_SHA"] = self.git("rev-parse", "HEAD")

    def git(self, *args):
        return subprocess.check_output(
            ["git", *args], cwd=self.repo, env=self.env, text=True
        ).strip()

    def job(self, mode, success=True):
        result = subprocess.run(
            ["bash", str(SCRIPT), mode], cwd=self.repo, env=self.env,
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode == 0, success, result.stdout + result.stderr)

    def collect(self):
        entry = {"variants": [{"path": "/" + self.image.as_posix()}, {"path": "/img/header.webp"}]}
        (self.repo / self.manifest).write_text(json.dumps({"images": {"/img/header.webp": entry}}))
        (self.repo / self.image).write_bytes(b"RIFF\x00binary fixture")
        (self.repo / "other.md").write_text("unrelated")
        self.job("collect")
        self.assertEqual(self.output.read_text(), "changed=true\n")
        self.assertEqual(self.git("diff", "--cached", "--name-only"), "")

    def test_only_generated_files_reach_main_with_one_verification_dispatch(self):
        self.collect()
        self.env["INDIEWEB_CACHE_ONLY"] = "true"
        self.job("publish")
        head = self.git("rev-parse", "HEAD")
        self.assertEqual(self.git("rev-parse", "origin/main"), head)
        self.assertEqual(self.git("show", "HEAD:other.md"), "original")
        self.assertEqual(self.git("show", f"HEAD:{self.image}"), "RIFF\x00binary fixture")
        self.assertEqual(self.dispatch.read_text().splitlines(), [
            "workflow", "run", "deploy.yml", "--ref", "main", "-f",
            f"image_sync_sha={head}", "-f", "indieweb_cache_only=true",
        ])
        self.output.write_text("")
        self.env.update(GITHUB_SHA=head, IMAGE_SYNC_SHA=head, GITHUB_EVENT_NAME="workflow_dispatch")
        self.job("collect")
        self.assertEqual(self.output.read_text(), "")
        (self.repo / self.image).write_bytes(b"unexpected change")
        self.job("collect", success=False)

    def test_newer_main_is_never_overwritten(self):
        self.collect()
        self.git("commit", "--allow-empty", "-qm", "newer main")
        newer = self.git("rev-parse", "HEAD")
        self.git("push", "-q", "origin", "main")
        self.git("checkout", "-q", "--detach", self.env["GITHUB_SHA"])
        self.job("publish")
        self.assertEqual(self.git("rev-parse", "origin/main"), newer)
        self.assertFalse(self.dispatch.exists())

    def test_unexpected_files_and_pull_requests_cannot_write(self):
        (self.repo / self.image).parent.joinpath("unlisted.webp").write_bytes(b"unlisted")
        self.collect()
        self.job("publish", success=False)
        self.env["GITHUB_EVENT_NAME"] = "pull_request"
        self.job("collect", success=False)
        self.job("publish", success=False)
        self.assertEqual(self.git("rev-parse", "origin/main"), self.env["GITHUB_SHA"])
        self.assertFalse(self.dispatch.exists())


if __name__ == "__main__":
    unittest.main()
