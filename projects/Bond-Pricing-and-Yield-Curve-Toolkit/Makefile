# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
.PHONY: install lint format test

install:
	poetry install

lint:
	poetry run ruff check .
	poetry run black --check .

format:
	poetry run black .
	poetry run ruff check --fix .

test:
	poetry run pytest
