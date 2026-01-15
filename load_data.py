from pathlib import Path
import shutil
import os
import kagglehub as kg


if __name__ == "__main__":
    # Download latest version of dataset if not already downloaded
    data_path = Path('./SAML-D.csv')
    # Dynamically find the user home directory
    home_dir = os.path.expanduser("~")
    cache_path = os.path.join(home_dir, ".cache", "kagglehub", "datasets",
                              "berkanoztas", "synthetic-transaction-monitoring-dataset-aml")

    if not data_path.is_file():
        if os.path.exists(cache_path):
            shutil.rmtree(cache_path)
            print("Cache cleared")

        path = kg.dataset_download(
            "berkanoztas/synthetic-transaction-monitoring-dataset-aml")
        shutil.move(os.path.join(path, 'SAML-D.csv'), './')
