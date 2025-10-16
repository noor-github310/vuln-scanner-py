#!/usr/bin/env bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
echo "Setup complete. Activate the venv with: source .venv/bin/activate"
