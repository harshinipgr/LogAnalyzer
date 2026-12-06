from fastapi import APIRouter, status

from app.schemas.log import LogIn

router = APIRouter(prefix="/logs", tags=["logs"])


@router.post("/ingest", status_code=status.HTTP_202_ACCEPTED)
def ingest_log(log: LogIn):
    return {"received": log}