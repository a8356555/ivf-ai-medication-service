# IVF Medication Prediction System

Backend service for predicting IVF medication endpoints using Machine Learning.

## Features
- **API**: FastAPI-based REST API.
- **ML**: Scikit-learn integration for Starting Dose, Dose Adjustment, OHSS Risk.
- **Workflow**: Complex logic support (e.g., Cascading predictions, Age-based model selection).
- **Performance**: Async-ready, high-performance execution.

## Requirements
- Python 3.9+
- [uv](https://github.com/astral-sh/uv) (Recommended for package management)

## Setup

1. **Install uv** (if not installed):
   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

2. **Install Dependencies**:
   ```bash
   uv sync
   ```

3. **Activate Virtual Environment**:
   ```bash
   source .venv/bin/activate
   ```

## Development

- **Run Server**:
  ```bash
  uv run uvicorn app.main:app --reload
  ```

- **Run Tests**:
  ```bash
  uv run pytest
  ```

- **Linting**:
  ```bash
  uv run ruff check .
  ```

- **Formatting**:
  ```bash
  uv run ruff format .
  ```

## Pre-commit Hooks

To ensure code quality, install the git hooks:
```bash
uv pip install pre-commit
pre-commit install
```
