"""Behavior test of render.sh with a FAKE `uv` (no manim, no rendering).
usage: render_sh.py <src_dir> <scratch_dir>"""
import os
import pathlib
import shutil
import stat
import subprocess
import sys

src, scratch = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
render = pathlib.Path(__file__).resolve().parent.parent / "render" / "render.sh"
if scratch.exists():
    shutil.rmtree(scratch)
scratch.mkdir(parents=True)
log = scratch / "uv.log"
fake = scratch / "uv"
fake.write_text('#!/bin/sh\necho "$@" >> "%s"\n' % log)
fake.chmod(fake.stat().st_mode | stat.S_IXUSR)
env = dict(os.environ, PATH=str(scratch) + os.pathsep + os.environ["PATH"])

# Missing quality: must fail with the usage hint and run nothing.
r = subprocess.run(["bash", str(render)], capture_output=True, text=True, env=env)
assert r.returncode != 0 and "quality l|m|h|k" in r.stderr, r
assert not log.exists(), "uv must not run without arguments"

# Two scenes at quality l: one `uv run manim -ql <file> <scene>` per scene.
r = subprocess.run(["bash", str(render), "l", "scenes/fibonacci.py", "FibonacciSpiral", "FibonacciShort"],
                   capture_output=True, text=True, env=env)
assert r.returncode == 0, r
lines = sorted(log.read_text().splitlines())
assert lines == ["run manim -ql scenes/fibonacci.py FibonacciShort",
                 "run manim -ql scenes/fibonacci.py FibonacciSpiral"], lines
print("render.sh ok")
