"""FastAPI application and HTTP routes."""

from __future__ import annotations

import asyncio
import logging
from pathlib import Path
from typing import Annotated

from fastapi import Depends, FastAPI, File, Request, UploadFile
from fastapi.exceptions import RequestValidationError
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import ValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.config import Settings, settings
from app.providers import ExtractionProvider, ProviderError, ProviderUnavailable, get_provider
from app.rendering.dashboard_page import render_dashboard
from app.rendering.error_page import render_error_page
from app.rendering.upload_page import render_upload_page
from app.schemas.dashboard import DashboardDocument
from app.services.image_validation import ImageValidationError, validate_image

logger = logging.getLogger(__name__)


def create_app(config: Settings = settings) -> FastAPI:
    app = FastAPI()
    static_dir = Path(__file__).resolve().parent / "static"
    app.mount("/static", StaticFiles(directory=static_dir), name="static")

    app.state.settings = config
    app.dependency_overrides[get_provider] = lambda: get_provider(config)

    @app.middleware("http")
    async def security_headers(request: Request, call_next):
        if request.url.path == "/analyze" and request.method == "POST":
            cap = config.max_upload_bytes + 64 * 1024
            content_length = request.headers.get("content-length")
            if content_length is not None:
                try:
                    too_large = int(content_length) > cap
                except ValueError:
                    too_large = True
                if too_large:
                    response = HTMLResponse(render_error_page("size"), status_code=413)
                    response.headers["Cache-Control"] = "no-store"
                    return add_security_headers(response, request.url.path)
            else:
                response = HTMLResponse(render_error_page("length_required"), status_code=411)
                response.headers["Cache-Control"] = "no-store"
                return add_security_headers(response, request.url.path)
        response = await call_next(request)
        return add_security_headers(response, request.url.path)

    def add_security_headers(response, path: str):
        response.headers["Content-Security-Policy"] = (
            "default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self'; "
            "form-action 'self'; base-uri 'none'; frame-ancestors 'none'"
        )
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["Referrer-Policy"] = "no-referrer"
        response.headers["X-Frame-Options"] = "DENY"
        if path in {"/", "/analyze"}:
            response.headers["Cache-Control"] = "no-store"
        return response

    def error(kind: str, status: int) -> HTMLResponse:
        logger.info("request failed status=%d kind=%s", status, kind)
        return HTMLResponse(render_error_page(kind), status_code=status)

    @app.exception_handler(RequestValidationError)
    async def request_validation_error(_request: Request, _exc: RequestValidationError):
        return error("request_invalid", 400)

    @app.exception_handler(StarletteHTTPException)
    async def http_error(_request: Request, exc: StarletteHTTPException):
        return error("request_invalid", exc.status_code)

    @app.get("/", response_class=HTMLResponse)
    async def upload_page() -> str:
        return render_upload_page(config)

    @app.get("/healthz")
    async def healthz() -> JSONResponse:
        return JSONResponse({"status": "ok"})

    @app.post("/analyze", response_class=HTMLResponse)
    async def analyze(
        file: Annotated[UploadFile, File()],
        provider: Annotated[ExtractionProvider, Depends(get_provider)],
    ) -> HTMLResponse:
        chunks: list[bytes] = []
        total = 0
        try:
            while chunk := await file.read(64 * 1024):
                total += len(chunk)
                if total > config.max_upload_bytes:
                    return error("size", 413)
                chunks.append(chunk)
        except Exception:
            return error("internal", 500)
        finally:
            await file.close()
        data = b"".join(chunks)
        try:
            image = await asyncio.to_thread(
                validate_image,
                data,
                file.filename or "",
                file.content_type,
                max_bytes=config.max_upload_bytes,
                max_pixels=config.max_pixels,
            )
        except ImageValidationError as exc:
            statuses = {"empty": 400, "corrupt": 400, "type": 415, "size": 413, "pixels": 413}
            kind = "empty" if not data else exc.kind
            return error(kind, statuses.get(kind, 400))
        except Exception:
            return error("internal", 500)
        try:
            raw = await asyncio.to_thread(provider.extract, image)
            document = await asyncio.to_thread(DashboardDocument.model_validate, raw)
            return HTMLResponse(render_dashboard(document, css_href="/static/app.css"))
        except ProviderUnavailable:
            return error("unavailable", 503)
        except ProviderError:
            return error("invalid_output", 502)
        except ValidationError:
            return error("invalid_output", 502)
        except Exception:
            return error("internal", 500)

    return app


app = create_app()
