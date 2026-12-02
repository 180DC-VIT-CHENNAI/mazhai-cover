# Contributing to Mazhai Cover

1. Create a branch for your change.
2. Keep the public function signatures in `src/mazhai/` stable; other modules depend on them.
3. Run `pytest -q` and `python -m mazhai.main` before opening a pull request.
4. Open the pull request with the template and describe what you changed and how you verified it.

Don't commit secrets. Read keys and tokens from environment variables.
