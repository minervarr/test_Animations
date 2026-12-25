"""Import the scene module when manim is available; exit 77 (ctest SKIP) otherwise."""
import importlib.util
import pathlib
import sys

try:
    import manim  # noqa: F401
except ImportError:
    print("manim not installed: skipped")
    sys.exit(77)
path = pathlib.Path(sys.argv[1]) / "educationEnglish" / "scenes" / "fibonacci.py"
spec = importlib.util.spec_from_file_location("fibonacci", path)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
assert issubclass(mod.FibonacciSpiral, manim.Scene)
print("import ok")
