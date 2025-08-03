from fastapi import FastAPI, UploadFile, File
import os
import shutil
from transcriber import transcribe_audio
from ai_rewriter import rewrite_text_with_azure
from notion_saver import save_note_to_notion

app = FastAPI()


@app.post("/upload-audio/")
async def upload_audio(file: UploadFile = File(...)):
    audio_path = f"audio_files/{file.filename}"

    with open(audio_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Step 1: Transcribe
    raw_text = transcribe_audio(audio_path)

    # Step 2: Rewrite using Azure GPT-4
    rewritten_note = rewrite_text_with_azure(raw_text)

    # Step 3: Save to Notion
    title = save_note_to_notion(rewritten_note)

    return {"status": "success", "title": title, "note": rewritten_note}
