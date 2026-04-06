from fastapi import FastAPI
from contextlib import asynccontextmanager
import uvicorn
from app.Routes.processing_route import processing_router
from starlette.middleware.cors import CORSMiddleware





app = FastAPI(title='Bulk Insert Pipeline')
app.add_middleware(
        CORSMiddleware,
        allow_origins=['*'],
        allow_credentials=True,
        allow_methods=['*'],
        allow_headers=['*'],
    )



app.include_router(router=processing_router)

if __name__ == '__main__':
    uvicorn.run(app, host="0.0.0.0", port=8000)


    