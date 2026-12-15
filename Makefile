VENV = .venv
SRC = src

PYTHON := ${VENV}/bin/python3

FLAKE8_FLAGS := --extend-exclude .venv
MYPY_FLAGS := --warn-return-any --warn-unused-ignores \
              --ignore-missing-imports --disallow-untyped-defs \
              --check-untyped-defs

CHECKS := check_uv check_flake8 check_mypy

check_tools: $(CHECKS)

$(CHECKS): check_%:
	@command -v $* >/dev/null 2>&1 || { \
		echo "Error: $* is not installed." >&2; \
		echo "Please install $* in order to run this program" >&2; \
		exit 1; \
	}

install: check_uv
	uv sync

run: check_uv ${VENV}
	uv run $(PYTHON) -m ${SRC}

debug: check_uv ${VENV}
	uv run $(PYTHON) -m pdb $(MAIN) $(CONFIG)

clean: check_flake8 check_mypy
	find . -type d -name "__pycache__" -not -path "./${VENV}/*" -prune -exec rm -rf {} +
	rm -rf .mypy_cache .pytest_cache

fclean: clean
	rm -rf ${VENV}

lint:
	$(PYTHON) -m flake8 . $(FLAKE8_FLAGS)
	$(PYTHON) -m mypy . $(MYPY_FLAGS)


.PHONY: install run debug clean fclean lint