#!/usr/bin/env bash

set -e

echo "Formatting..."
black src/
isort src/

echo "Linting..."
ruff check src/ --fix

echo "Type checking..."
mypy src/

echo "Running tests..."
pytest tests/

echo "All checks passed!"