
from src import client


class FakeResponse:
    def __init__(self, status_code, records=None, headers=None):
        self.status_code = status_code
        self.records = records or []
        self.headers = headers or {}

    def json(self):
        return self.records

    def raise_for_status(self):
        if self.status_code >= 400:
            raise Exception(f"HTTP Error: {self.status_code}")


def test_fetch_all_refreshes_token(monkeypatch):
    tokens = iter(["old-token", "new-token"])
    monkeypatch.setattr(
        client,
        "get_access_token",
        lambda: next(tokens),
    )

    calls = []

    def fake_get(url, params, headers, timeout):
        calls.append(headers["Authorization"])

        if len(calls) == 1:
            return FakeResponse(401)

        return FakeResponse(200, records=[{"id": 1}])

    monkeypatch.setattr(client.requests, "get", fake_get)

    records = client.fetch_all("http://test-api/customers")

    assert records == [{"id": 1}]
    assert calls == ["Bearer old-token", "Bearer new-token"]


def test_fetch_all_waits_when_rate_limit_is_zero(monkeypatch):
    monkeypatch.setattr(
        client,
        "get_access_token",
        lambda: "test-token",
    )

    responses = iter([
        FakeResponse(
            200,
            records=[{"id": i} for i in range(5)],
            headers={"X-RateLimit-Remaining": "0"},
        ),
        FakeResponse(
            200,
            records=[{"id": 6}],
            headers={"X-RateLimit-Remaining": "10"},
        ),
    ])

    offsets = []

    def fake_get(url, params, headers, timeout):
        offsets.append(params["offset"])
        return next(responses)

    monkeypatch.setattr(client.requests, "get", fake_get)

    sleep_calls = []
    monkeypatch.setattr(
        client.time,
        "sleep",
        lambda seconds: sleep_calls.append(seconds),
    )

    records = client.fetch_all("http://test-api/customers")

    assert len(records) == 6
    assert offsets == [0, 5]
    assert sleep_calls == [1]
