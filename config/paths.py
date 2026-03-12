from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

def get_testdata_file(env: str):
    return BASE_DIR / "data" / env / "testdata.json"