from fastapi import FastAPI, UploadFile, File
import shutil
from pdf_reader import read_pdf
from gemini_service import generate_story

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Welcome to Story Tutor AI!"}


@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    file_path = f"../uploads/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = read_pdf(file_path)

    story = generate_story(text)

    return {
        "filename": file.filename,
        "story": story
    }