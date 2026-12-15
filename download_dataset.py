from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
DEST = DATA_DIR / "Mall_Customers.csv"
URL = "https://raw.githubusercontent.com/rithwik00/Mall-Customer-Dataset/main/Mall_Customers.csv"

def main():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if DEST.exists():
        print(f"Dataset already exists: {DEST}")
        return
    print("Downloading Mall Customers dataset...")
    request = Request(URL, headers={"User-Agent": "Customer-Segmentation-Project"})
    try:
        with urlopen(request, timeout=30) as response:
            content = response.read()
        if not content.startswith(b"CustomerID,"):
            raise RuntimeError("Downloaded file did not look like the expected CSV.")
        DEST.write_bytes(content)
        print(f"Saved dataset: {DEST} ({len(content)} bytes)")
    except Exception as exc:
        raise SystemExit(
            "Dataset download failed. Check your internet connection and try again. "
            f"Details: {exc}"
        )

if __name__ == "__main__":
    main()
