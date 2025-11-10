# Minimal Makefile for the War Game Enhanced project

PY ?= python3

.PHONY: run clean

run:
	$(PY) runner.py

clean:
	find . -name "__pycache__" -type d -prune -exec rm -rf {} +


