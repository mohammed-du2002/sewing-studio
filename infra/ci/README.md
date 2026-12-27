# CI

The GitHub Actions workflow is `.github/workflows/ci.yml`. It installs `backend[dev]`, then runs Ruff, mypy, and pytest. It does not build web or mobile apps, because those shells are later tasks.
