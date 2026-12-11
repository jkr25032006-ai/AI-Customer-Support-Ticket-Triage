
import io
import uuid
import pandas as pd

from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel, Field
from ai_service import classify_ticket
from database import (
    init_db,
    save_ticket,
    get_all_tickets,
    get_statistics
)

app = FastAPI(
    title="AI Customer Support Ticket Triage",
    version="1.0.0"
)

init_db()


class TicketRequest(BaseModel):

    subject: str = Field(min_length=1, max_length=200)
    body: str = Field(min_length=1, max_length=2000)


@app.get("/")
def home():

    return {
        "message": "AI Ticket Triage API is running",
        "status": "PASS"
    }


@app.post("/classify")
def classify(request: TicketRequest):

    try:

        result = classify_ticket(
            request.subject,
            request.body
        )

        ticket = {
            "id": str(uuid.uuid4()),
            "subject": request.subject,
            "body": request.body,
            **result
        }

        save_ticket(ticket)

        return ticket

    except Exception:

        raise HTTPException(
            status_code=502,
            detail="AI classification failed. Please try again."
        )


@app.get("/tickets")
def tickets():

    return get_all_tickets()


@app.get("/statistics")
def statistics():

    return get_statistics()


@app.post("/upload")
def upload_csv(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".csv"):

        raise HTTPException(
            status_code=400,
            detail="Please upload a CSV file"
        )

    try:

        contents = file.file.read()
        df = pd.read_csv(io.BytesIO(contents))

    except Exception:

        raise HTTPException(
            status_code=400,
            detail="Invalid CSV file"
        )

    if not {"subject", "body"}.issubset(df.columns):

        raise HTTPException(
            status_code=400,
            detail="CSV must contain subject and body columns"
        )

    if len(df) > 40:

        raise HTTPException(
            status_code=400,
            detail="Maximum 40 tickets per upload"
        )

    results = []
    errors = []

    for index, row in df.iterrows():

        try:

            if pd.isna(row["subject"]) or pd.isna(row["body"]):
                raise ValueError("Missing ticket content")

            request = TicketRequest(
                subject=str(row["subject"]),
                body=str(row["body"])
            )

            result = classify_ticket(
                request.subject,
                request.body
            )

            ticket = {
                "id": str(uuid.uuid4()),
                "subject": request.subject,
                "body": request.body,
                **result
            }

            save_ticket(ticket)
            results.append(ticket)

        except Exception:

            errors.append({
                "row": int(index) + 1,
                "error": "Ticket processing failed"
            })

    return {
        "total_processed": len(results),
        "failed": len(errors),
        "tickets": results,
        "errors": errors
    }

from pathlib import Path
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

STATIC_DIR = Path(__file__).resolve().parent / "static"

app.mount(
    "/static",
    StaticFiles(directory=STATIC_DIR),
    name="static"
)

@app.get("/dashboard")
def dashboard():
    return FileResponse(STATIC_DIR / "index.html")
