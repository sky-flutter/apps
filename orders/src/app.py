import uvicorn
import os
import requests
from fastapi import FastAPI, Request, status
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

app = FastAPI()

# add your router here ex: app.include_router(users,prefix="/user")
PRODUCTS_API_URL = os.environ.get('PRODUCTS_API_URL', '')
print(f"URL :: {PRODUCTS_API_URL}")


@app.get("/health")
def health():
    return JSONResponse({'status': 'ok'})


@app.get("/service/type")
def service_type():
    return JSONResponse({'type': 'orders'})


@app.get("/service/products/type")
def products_service_type():
    response = requests.get(f'{PRODUCTS_API_URL}/service/type')
    return response.json()


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    error_dict = {}
    for error in exc.errors():
        error_dict[error['loc'][-1]] = error['msg']
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content=jsonable_encoder({"error": error_dict, "code": 400}),
    )


if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=3002, reload=False)

