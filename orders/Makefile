VENV = .venv
PYTHON = $(VENV)/bin/python

setup:
	poetry install --no-root
run:
	$(PYTHON) src/app.py

clean:
	rm -rf .venv