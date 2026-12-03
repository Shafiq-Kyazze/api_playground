lint:
	isort .
	ruff check --fix .
	ruff format .
	mypy .
	ty check .

db: #launch the database container without pulling
	docker compose -f ./docker/docker-compose.yaml up --detach --no-build db adminer

app: #launch the application container with rebuild
	docker compose -f ./docker/docker-compose.yaml up  --build migrate app

setup-hooks:
	uv sync --group dev
	uv run pre-commit install

run-hooks:
	uv run pre-commit run --all-files

test:
	uv run pytest
