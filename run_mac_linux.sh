#!/bin/bash
set -e
cd "$(dirname "$0")"

echo "=========================================="
echo " Customer Segmentation - Project Launcher"
echo "=========================================="

if [ ! -d ".venv" ]; then
    echo "[1/4] Creating Python virtual environment..."
    python3 -m venv .venv
else
    echo "[1/4] Using existing .venv environment..."
fi

echo "[2/4] Activating environment..."
source .venv/bin/activate

echo "[3/4] Installing project dependencies..."
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

echo "[4/4] Checking dataset..."
python download_dataset.py

echo "Launching Streamlit..."
python -m streamlit run app.py
