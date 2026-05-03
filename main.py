from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
import httpx

app = FastAPI(title="Devin API Dashboard")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DEVIN_API = "https://api.devin.ai/v1"


@app.get("/")
async def serve_index():
    return FileResponse("index.html", media_type="text/html")


@app.api_route("/api/{path:path}", methods=["GET", "POST", "PUT", "PATCH", "DELETE"])
async def proxy(path: str, request: Request):
    """Proxy requests to the Devin API to avoid CORS issues."""
    target = f"{DEVIN_API}/{path}"

    headers = {}
    if auth := request.headers.get("authorization"):
        headers["Authorization"] = auth
    if ct := request.headers.get("content-type"):
        if "multipart/form-data" not in ct:
            headers["Content-Type"] = ct

    body = await request.body()

    async with httpx.AsyncClient(timeout=120) as client:
        if "multipart/form-data" in (request.headers.get("content-type") or ""):
            form = await request.form()
            files = {}
            data = {}
            for key, value in form.items():
                if hasattr(value, "read"):
                    content = await value.read()
                    files[key] = (value.filename, content, value.content_type)
                else:
                    data[key] = value
            resp = await client.request(
                request.method,
                target,
                headers={"Authorization": headers.get("Authorization", "")},
                files=files,
                data=data,
            )
        else:
            resp = await client.request(
                request.method,
                target,
                headers=headers,
                content=body if body else None,
            )

    return Response(
        content=resp.content,
        status_code=resp.status_code,
        headers={"Content-Type": resp.headers.get("content-type", "application/json")},
    )
