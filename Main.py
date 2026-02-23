from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
# Notice we added the new function to the import list here:
from engine import get_file_hash, save_to_ledger, get_all_fingerprints
import uvicorn

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/verify")
async def verify_media(file: UploadFile = File(...)):
    file_bytes = await file.read()
    dna = get_file_hash(file_bytes)
    save_to_ledger(file.filename, dna)
    return {"veriflow_id": dna}

# NEW ROUTE: When the website asks for "/history", it sends the database info
@app.get("/history")
async def get_history():
    data = get_all_fingerprints()
    return {"history": data}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)