from fastapi import FastAPI
from . import models
from .database import engine 
from .routers import posts,user,auth,votes
from .config import settings
from fastapi.middleware.cors import CORSMiddleware

APP = FastAPI()

origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "https://www.google.com"

]

APP.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


APP.include_router(posts.router)
APP.include_router(user.router)
APP.include_router(auth.router)
APP.include_router(votes.router)






