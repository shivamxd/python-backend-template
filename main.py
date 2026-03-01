import fastapi
import uvicorn

fastapi_app = fastapi.FastAPI()

if __name__ == '__main__':
    uvicorn.run(
        "main:fastapi_app",
        host="0.0.0.0",
        port=8443
    )