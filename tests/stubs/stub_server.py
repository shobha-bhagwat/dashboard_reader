"""Local demo server that returns clearly fake stub dashboard data."""

import uvicorn

from app.main import app
from app.providers import get_provider
from tests.stubs.stub_dashboard import STUB_DOCUMENT


class StubProvider:
    def extract(self, image: object) -> dict:
        return STUB_DOCUMENT


app.dependency_overrides[get_provider] = lambda: StubProvider()

if __name__ == "__main__":
    print("!!! WARNING: ALL DASHBOARD OUTPUT IS FAKE STUB DATA !!!")
    uvicorn.run(app, host="127.0.0.1", port=8000)
