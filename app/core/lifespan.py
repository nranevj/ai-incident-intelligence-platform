from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.llm.openai_client import create_openai_client


@asynccontextmanager
async def lifespan(app: FastAPI):

    async with create_openai_client() as client:

        app.state.openai_client = client

        print("OpenAI client initialized.")

        try:
            yield
        finally:
            print("Application shutting down.")

    print("OpenAI client closed.")