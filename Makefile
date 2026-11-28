.PHONY: help install test lint clean run-api run-eval

help:
	@echo "Clinical Dental RAG System - Make Commands"
	@echo ""
	@echo "  make install      Install dependencies"
	@echo "  make test         Run unit tests"
	@echo "  make test-config  Test configuration"
	@echo "  make lint         Run linting (ruff)"
	@echo "  make clean        Clean generated files"
	@echo "  make run-api      Start API server"
	@echo "  make run-eval     Run evaluation suite"
	@echo ""

install:
	pip install -r requirements.txt

test:
	pytest tests/ -v

test-config:
	python test_config.py

lint:
	@command -v ruff >/dev/null 2>&1 && ruff check . || echo "ruff not installed, skipping lint"

clean:
	rm -rf __pycache__ */__pycache__ .pytest_cache
	rm -rf vector_db/
	rm -f .vector_store_id
	rm -f eval_results.json
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete

run-api:
	python api_server.py

run-eval:
	python eval_rag.py
