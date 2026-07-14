from pathlib import Path

import kagglehub


def download_dataset():
    DATASET_SOURCES=['swaptr/fifa-wc-2026-players', 'swaptr/fifa-wc-2026-teams', 'mominullptr/fifa-world-cup-2026-dataset', 'swaptr/fifa-wc-2026-matches', 'sahilmo/fifa-world-cup-2026-datasetgroup-stage']
    PROJECT_ROOT = Path(__file__).resolve().parents[2]
    RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"

    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

    for dataset in DATASET_SOURCES:
        downloaded_path = kagglehub.dataset_download(
            dataset,
            output_dir=str(RAW_DATA_DIR) + "/" + dataset.split("/")[-1],
            force_download=True,
        )

        print(f"Downloaded to: {downloaded_path}")
        
if __name__ == "__main__":
    download_dataset()  