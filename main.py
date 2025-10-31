from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict
import re

app = FastAPI()

class AttachmentRequest(BaseModel):
    attachments: Dict[str, str]

@app.post("/file")
async def detect_mime_type(request: AttachmentRequest):
    data_uri = request.attachments.get("url")
    if not data_uri:
        raise HTTPException(status_code=400, detail="Missing 'url' in attachments")

    match = re.match(r"^data:([^;,]+)", data_uri)
    if not match:
        return {"type": "unknown"}

    mime = match.group(1)

    if mime.startswith("image/"):
        return {"type": "image"}
    elif mime.startswith("text/"):
        return {"type": "text"}
    elif mime.startswith("application/"):
        return {"type": "application"}
    else:
        return {"type": "unknown"}

@app.get("/")
async def root():
    return {"message": "MIME Type Detector API running"}
