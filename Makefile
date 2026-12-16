.PHONY: check test lint setup verify-environment

check:
	python3 scripts/check_repository.py

test: check

lint:
	./scripts/precommit.sh run --all-files

setup:
	./scripts/bootstrap.sh

verify-environment:
	./scripts/verify-environment.sh --full
