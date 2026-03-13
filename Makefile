.PHONY: install run test clean

install:
	python3 -m venv venv
	venv/bin/pip install pytest

run:
	venv/bin/python main.py

test:
	venv/bin/pytest tests/

clean:
	rm -rf venv/ .pytest_cache/ __pycache__/ src/__pycache__/ src/core/__pycache__/ tests/__pycache__/
