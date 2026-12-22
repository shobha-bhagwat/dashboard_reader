# Test stubs

Files named `stub_*` in this directory are hand-written fakes for unit tests.
They are not model responses, must never be used as recorded fixtures, and must
never be counted in benchmarks.
# Stub demo server

This local demo uses hand-written fake dashboard data. **All output is FAKE.**
The app does not keep the image after the request. The web framework may use a temporary
file while processing the upload.
Run from the repository root in Windows PowerShell:

```powershell
.\.venv\Scripts\python.exe -m tests.stubs.stub_server
```

Open `http://127.0.0.1:8000/` and upload a PNG or JPEG screenshot. No model is
called.
