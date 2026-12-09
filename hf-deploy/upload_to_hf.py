"""
Upload the hf-deploy staging folder to HuggingFace Space sk3306/itl-backend.
Run: python upload_to_hf.py
Requires: pip install huggingface_hub  (already installed)
You must be logged in: hf auth login
"""
from pathlib import Path
from huggingface_hub import HfApi

REPO_ID = "sk3306/itl-backend"
REPO_TYPE = "space"
FOLDER = Path(__file__).parent  # this folder = hf-deploy/

api = HfApi()

print(f"Uploading {FOLDER} → {REPO_ID} ...")
api.upload_folder(
    folder_path=str(FOLDER),
    repo_id=REPO_ID,
    repo_type=REPO_TYPE,
    ignore_patterns=["upload_to_hf.py", "*.pyc", "__pycache__", ".pytest_cache"],
    commit_message="deploy: combined FastAPI backend via Gradio SDK",
)
print("Done! Space will rebuild in ~2-3 min.")
print(f"URL: https://{REPO_ID.replace('/', '-')}.hf.space/health")
