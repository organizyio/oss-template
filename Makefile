.PHONY: check test lint

check:
	python3 scripts/check_repository.py

test: check

lint:
	./scripts/precommit.sh run --all-files
