from fastapi import FastAPI
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from api.database import get_db
from api import crud
from api.schemas import *

app = FastAPI(

    title="Medical Telegram Warehouse API",

    description="""
Analytical API built on the PostgreSQL warehouse.

Provides insights into:

- Top Products
- Channel Activity
- Message Search
- Visual Content Statistics
""",

    version="1.0"

)


@app.get("/")

def home():

    return {

        "message":

        "Medical Telegram Warehouse API"

    }


######################################################
# Endpoint 1
######################################################


@app.get(

    "/api/reports/top-products",

    response_model=list[TopProduct],

    summary="Top mentioned products"

)

def top_products(

    limit: int = 10,

    db: Session = Depends(get_db)

):

    return crud.get_top_products(

        db,

        limit

    )


######################################################
# Endpoint 2
######################################################


@app.get(

    "/api/channels/{channel_name}/activity",

    response_model=ChannelActivity,

    summary="Channel activity"

)

def channel_activity(

    channel_name: str,

    db: Session = Depends(get_db)

):

    result = crud.get_channel_activity(

        db,

        channel_name

    )

    if result is None:

        raise HTTPException(

            status_code=404,

            detail="Channel not found"

        )

    return result


######################################################
# Endpoint 3
######################################################


@app.get(

    "/api/search/messages",

    response_model=list[MessageResult],

    summary="Search messages"

)

def search_messages(

    query: str,

    limit: int = 20,

    db: Session = Depends(get_db)

):

    return crud.search_messages(

        db,

        query,

        limit

    )


######################################################
# Endpoint 4
######################################################


@app.get(

    "/api/reports/visual-content",

    response_model=list[VisualContentStats],

    summary="Visual content statistics"

)

def visual_stats(

    db: Session = Depends(get_db)

):

    return crud.visual_content_stats(db)