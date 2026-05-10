from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from api.v1.router import api_router as api_v1_router
from api.v2.router import api_router as api_v2_router
from core.database import engine, Base

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Workshop API",
    description="API with versioning and OpenAPI documentation",
    version="1.0.0"
)

# Unified error handler
@app.exception_handler(Exception)
async def unified_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={"message": "An internal error occurred", "detail": str(exc)},
    )

# Versioning
app.include_router(api_v1_router, prefix="/api/v1")
app.include_router(api_v2_router, prefix="/api/v2")

@app.get("/")
def root():
    return {"message": "Welcome to the Workshop API. Go to /docs for documentation."}
