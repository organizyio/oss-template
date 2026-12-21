.PHONY: check test

check:
	python3 scripts/check_repository.py

-include go-library.mk

test: check
