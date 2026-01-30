start:
    uv run reflex run --env prod

dev:
    uv run reflex run --loglevel debug

typecheck:
    uv run ty check

lint:
    uv run ruff check --fix

format:
    uv run ruff format
