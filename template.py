import os
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
project_name = "Machine_Learning_with_MLflow"

# List of file names according to git guidelines
file_list = [
    ".gitignore",  # To specify intentionally untracked files to ignore
    "README.md",   # To provide an overview of the project
    "LICENSE",     # To specify the license for the project
    "requirements.txt",  # To list the dependencies of the project
    "setup.py",    # For packaging and installation (if applicable)
    "main.py",     # Entry point of the application
    "config.yaml", # Configuration file for the project
    "data/",       # Directory for datasets
    "notebooks/",  # Directory for Jupyter notebooks
    "src/",        # Directory for source code
    "tests/",      # Directory for test cases
    "docs/",        # Directory for documentation
    ".github/workflows/.gitkeep",  # To keep the workflows directory in git
    "Dockerfile"  # For containerization
    ]

for filepath in file_list:
    # Create directories if they do not exist
    filepath = Path(filepath)
    filedir, filename = os.path.split(filepath)

    if filedir != "":
        os.makedirs(filedir, exist_ok=True)
        logging.info(f"Created directory: {filedir} for file: {filename}")
    if (not os.path.exists(filepath)) or (os.path.getsize(filepath) == 0):
        with open(filepath, 'w') as f:
            pass
            logging.info(f"Created empty file: {filepath}")
    else:
        logging.info(f"File: {filename} already exists: {filepath} is not empty.")