# Contributing to ClaudeKit

Thank you for your interest in contributing! 🎉

## Getting Started

1. Fork the repository
2. Clone your fork:
   ```bash
   git clone https://github.com/yourusername/claudekit.git
   cd claudekit
   ```
3. Install in development mode:
   ```bash
   pip install -e ".[dev]"
   ```

## Making Changes

- Create a new branch: `git checkout -b feature/your-feature-name`
- Make your changes
- Add or update tests in `tests/`
- Run tests: `pytest`
- Format code: `black . && ruff check .`
- Commit and open a Pull Request

## Code Style

- We use `black` for formatting and `ruff` for linting
- All public functions must have docstrings
- Type hints are encouraged

## Reporting Bugs

Open an issue at https://github.com/yourusername/claudekit/issues with:
- Python version
- ClaudeKit version
- Minimal reproduction steps
- Expected vs actual behavior

## Feature Requests

Open an issue with the `enhancement` label. We welcome ideas!
