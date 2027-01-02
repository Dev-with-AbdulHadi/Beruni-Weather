from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from .route import router
from pathlib import Path as FilePath

app = FastAPI()
app.include_router(router)

BASE_DIR = FilePath(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"

@app.get("/")
def home():
    target = (FRONTEND_DIR / "index.html").resolve()
    if not target.exists():
        raise HTTPException(status_code=404,detail="File not found.")
    return FileResponse(target)

@app.get("/script.js")
def serve_script():
    target = (FRONTEND_DIR / "script.js").resolve()

    if not target.exists():
        raise HTTPException(status_code=404,detail="script.js not found.")

    return FileResponse(target, media_type="application/javascript")
