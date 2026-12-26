"""Static checks of the Manim workspace; no manim, no rendering."""
import ast
import pathlib
import subprocess
import sys
import tomllib

root = pathlib.Path(sys.argv[1]) / "educationEnglish"
tree = ast.parse((root / "scenes" / "fibonacci.py").read_text())
classes = {n.name for n in ast.walk(tree) if isinstance(n, ast.ClassDef)}
assert {"FibonacciSpiral", "FibonacciShort"} <= classes, classes
meta = tomllib.loads((root / "pyproject.toml").read_text())
assert meta["project"]["name"] == "educationenglish"
assert any(d.startswith("manim") for d in meta["project"]["dependencies"])
assert (root / "uv.lock").is_file() and (root / ".python-version").is_file()
render_sh = pathlib.Path(__file__).resolve().parent.parent / "render" / "render.sh"
r = subprocess.run(["bash", "-n", str(render_sh)], capture_output=True, text=True)
assert r.returncode == 0, r.stderr
print("static ok:", sorted(classes))
