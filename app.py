"""
HuggingFace Spaces entry point — plain FastAPI, no GPU/ZeroGPU dependency.
"""
import os
import uvicorn

from combined_backend import app

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 7860))
    uvicorn.run(app, host="0.0.0.0", port=port, log_level="info")
