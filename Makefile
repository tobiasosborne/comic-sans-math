# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright 2026 Comic Sans Math contributors.

PYTHON ?= .venv/bin/python
.PHONY: all setup font check proofs archive
all: check
setup:
	uv venv --allow-existing --python 3.11 .venv
	uv pip install --python $(PYTHON) -r requirements.txt
font:
	sha256sum --check sources/SHA256SUMS
	$(PYTHON) src/build.py
proofs: font
	bash tests/proofs.sh
	$(PYTHON) specimens/atlas.py
	$(PYTHON) specimens/viewer.py
	$(PYTHON) specimens/inspect_font.py fonts/ComicSansMath-Regular.otf
check: proofs
	$(PYTHON) tests/check.py
	$(PYTHON) tests/spacing.py > work/spacing.txt
	$(PYTHON) tests/counters.py > work/counters.txt
	python3 tests/outline.py > work/outline.txt
	cat work/spacing.txt work/counters.txt work/outline.txt
	cat work/audit.txt work/spacing.txt work/counters.txt work/outline.txt > proofs/Audit.txt
	sha256sum fonts/ComicSansMath-Regular.otf glyphs.tsv proofs/Microscope.html > SHA256SUMS
archive: check
	$(PYTHON) tests/archive.py
