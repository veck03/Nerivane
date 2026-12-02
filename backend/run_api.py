"""Start the Ocean Research FastAPI server."""

from pathlib import Path
import os
import sys

import uvicorn
from dotenv import load_dotenv

BACKEND_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BACKEND_DIR / "src"))
load_dotenv(BACKEND_DIR / ".env", override=True)

from src.api.main import app


if __name__ == "__main__":
    port = int(os.getenv("PORT", "8000"))
    uvicorn.run("run_api:app", host="0.0.0.0", port=port, reload=False)
