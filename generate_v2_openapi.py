import json
from fastapi.openapi.utils import get_openapi
from main import app
from api.v2.router import api_router as api_v2_router
from fastapi import FastAPI

def generate_v2_schema():
    v2_app = FastAPI(title="Workshop API v2", version="2.0.0")
    v2_app.include_router(api_v2_router)
    
    openapi_schema = get_openapi(
        title=v2_app.title,
        version=v2_app.version,
        routes=v2_app.routes,
    )
    
    with open("openapi_v2.json", "w") as f:
        json.dump(openapi_schema, f, indent=2)
    print("OpenAPI v2 schema generated successfully!")

if __name__ == "__main__":
    generate_v2_schema()
