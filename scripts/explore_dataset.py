from pathlib import Path

DATASET_ROOT = Path("D:/DataSet_Piano")

for path in DATASET_ROOT.iterdir():
    print(path.name)
