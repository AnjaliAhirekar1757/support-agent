from fastapi import FastAPI
import os
from dotenv import load_dotenv

from modules import TicketCreate, Ticket
from services import AIService
import uvicorn
load_dotenv()

#if os.getenv()


aiService = AIService()

tickets_db=[]


app = FastAPI()


@app.get("/health")
def health():
    return {"msg":"Backend is running"}


@app.post("/tickets")
def tickets(ticket: TicketCreate):
    tickets_id = len(tickets_db) + 1 

    prompt=f"""
you are a support, given a problem by user you should answer it politely, clearly and consisely.

user query:
title : {ticket.title}
description : {ticket.description}

"""
    
    response=aiService.generate_reply(prompt)

    new_ticket=Ticket(
        title=ticket.title,
        description=ticket.description,
        id=tickets_id,
        ai_reply=response)
    tickets_db.append(new_ticket)
    
    return {
        "msg":"Ticket created successfully",
        "ticket":new_ticket
    }

@app.get("/tickets")
def tickets():
    return tickets_db



if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",   # replace `main` with your filename (without .py)
        host="0.0.0.0",
        port=8000,
        reload=True
    )