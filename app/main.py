from fastapi import FastAPI, Request

app = FastAPI()

@app.get("/lab/inspect")
async def inspect_headers(request: Request):

    headers = dict(request.headers)

    return {
        "method": request.method,
        "url": str(request.url),
        "headers": headers
    }