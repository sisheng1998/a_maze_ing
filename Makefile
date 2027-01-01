NAME	= a_maze_ing.py
SRC	= $(NAME) mazegen
CONFIG	= config.txt

VENV	= venv
PYTHON	= python3
PIP	= $(PYTHON) -m pip

MYPY_FLAGS	= --warn-return-any \
		--warn-unused-ignores \
		--ignore-missing-imports \
		--disallow-untyped-defs \
		--check-untyped-defs

export PATH := $(CURDIR)/$(VENV)/bin:$(PATH)

all	: run

venv	:
	@if ! $(PYTHON) -m virtualenv --version >/dev/null 2>&1; then \
		$(PIP) install virtualenv; \
	fi
	@if [ ! -d "$(VENV)" ]; then \
		$(PYTHON) -m virtualenv $(VENV); \
	fi

install	: venv
	$(PIP) install -r requirements.txt

run	:
	$(PYTHON) $(NAME) $(CONFIG)

debug	:
	$(PYTHON) -m pdb $(NAME) $(CONFIG)

lint	:
	$(PYTHON) -m flake8 $(SRC)
	$(PYTHON) -m mypy $(SRC) ${MYPY_FLAGS}

lint-strict	:
	$(PYTHON) -m flake8 $(SRC)
	$(PYTHON) -m mypy $(SRC) ${MYPY_FLAGS} --strict

clean	:
	find . -type d \( -name "__pycache__" -o -name ".mypy_cache" \) -prune -exec rm -rf {} +

fclean	: clean
	rm -rf $(VENV)

.PHONY: all venv install run debug lint lint-strict clean fclean
