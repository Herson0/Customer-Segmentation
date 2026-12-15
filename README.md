# Customer Segmentation Dashboard

An interactive customer analytics dashboard built with Python, Streamlit, Plotly and K-Means clustering.

## Features
- Automatic Mall Customers dataset setup
- K-Means customer clustering
- Configurable number of clusters
- Customer profile summaries
- Interactive income, spending, age and gender charts
- Customer explorer and CSV export

## Quick start (macOS / Linux)

1. Extract the project ZIP.
2. Open the extracted `Customer-Segmentation` folder in VS Code.
3. Open Terminal in that folder.
4. Run:

   ```bash
   chmod +x run_mac_linux.sh
   ./run_mac_linux.sh
   ```

The script creates `.venv` if needed, installs dependencies, downloads the dataset into `data/`, and launches Streamlit.

## Quick start (Windows)

Double-click `run_windows.bat`, or run it from Command Prompt.

## Manual start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python download_dataset.py
streamlit run app.py
```

On Windows, activate with `.venv\Scripts\activate`.

## Dataset

The project downloads the 200-row Mall Customers CSV into `data/Mall_Customers.csv` from the public GitHub repository linked below. The app validates and normalizes column names before clustering.

Source: https://github.com/rithwik00/Mall-Customer-Dataset
