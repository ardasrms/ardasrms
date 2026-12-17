import tempfile, os, time

os.environ["DATABASE_URL"] = "sqlite:///" + tempfile.mkdtemp() + "/test.db"
os.environ["ADMIN_EMAIL"] = "owner@example.com"
from fastapi.testclient import TestClient
from backend.app import app, engine, meta
from src.prediction.core import language, clean
import pytest

c = TestClient(app)
account = {"email": "owner@example.com", "password": "abcdefgh89"}


def signup(email):
    r = c.post("/register", json=dict(account, email=email))
    assert r.status_code == 200
    return {"Authorization": "Bearer " + r.json()["token"]}


h = signup(account["email"])
other = signup("other@example.com")


def post(path="analyze", data=None, headers=h):
    return c.post(
        "/" + path,
        headers=headers,
        json={"text": "Dünya Güneş etrafında döner"} if data is None else data,
    )


def test_health():
    assert c.get("/health").json()["ok"]


def test_swagger():
    assert c.get("/docs").status_code == 200


def test_contract():
    assert "/chat" in c.get("/openapi.json").json()["paths"]


def test_schema():
    assert len(meta.tables) == 13


def test_duplicate():
    assert post("register", account).status_code == 409


def test_login():
    assert post("login", account).json()["token"]


def test_wrong():
    assert post("login", dict(account, password="wrong-password")).status_code == 401


def test_invalid_token():
    assert (
        c.get("/history", headers={"Authorization": "Bearer wrong"}).status_code == 401
    )


def test_guest():
    assert c.get("/history").status_code == 401


def test_admin():
    assert c.get("/admin", headers=h).json()["users"] == 2


def test_restricted():
    assert c.get("/admin", headers=other).status_code == 403


@pytest.mark.parametrize("value", ["", "a", "  ", "x" * 10001, "<p></p>"])
def test_input(value):
    assert post(data={"text": value}).status_code == 422


@pytest.mark.parametrize(
    "url",
    [
        "file:///tmp",
        "http://example.com",
        "https://localhost",
        "https://127.0.0.1",
        "https://user@science.nasa.gov",
        "https://science.nasa.gov:1234",
        "https://science.nasa.gov.evil",
        "xyz",
    ],
)
def test_url(url):
    assert post("analyze-url", {"url": url}).status_code == 422


def test_html():
    assert clean("<b>İğde</b>  &amp; çay") == "İğde & çay"


def test_tr():
    assert language("Öğün ve ışık") == "tr"


def test_en():
    assert language("This is the headline") == "en"


@pytest.mark.parametrize(
    "t,s",
    [
        ("Earth has one natural satellite", "supported"),
        ("Dünya'nın iki doğal uydusu vardır", "contradicted"),
        ("The Moon orbits Earth", "supported"),
        ("Earth has one natural satellite?", "unknown"),
        ("A claim without evidence", "unknown"),
    ],
)
def test_card(t, s):
    r = post(data={"text": t}).json()
    assert r["status"] == s and 0 <= r["risk"] <= 1


def test_model():
    r = post("predict", {"text": "Şok! Bu yeni haber"}).json()
    assert r["flags"] and r["clickbait"] and r["lang"] == "tr"


def test_long():
    assert post(data={"text": "abcd " * 2000}).status_code == 200


def test_missing(monkeypatch):
    def missing(l):
        raise FileNotFoundError

    monkeypatch.setattr("src.prediction.core.get", missing)
    assert post().status_code == 503


def test_batch():
    assert len(post("batch-predict", [{"text": "New report"}] * 2).json()) == 2


@pytest.mark.parametrize("n", [0, 26])
def test_batch_limit(n):
    assert post("batch-predict", [{"text": "abc"}] * n).status_code == 422


def test_pdf():
    assert c.get("/report/" + str(post().json()["id"]), headers=h).content.startswith(
        b"%PDF"
    )


def test_private():
    assert c.get("/history", headers=other).json() == []


def test_isolate():
    assert post("favorite", {"id": post().json()["id"]}, other).status_code == 404


def test_chat():
    i = post().json()["id"]
    assert "nasa.gov" in post("chat", {"id": i, "question": "Kaynak?"}).json()["answer"]
    assert c.get("/chats", headers=h).json()[0]["analysis_id"] == i


def test_vote():
    assert post("feedback", {"id": post().json()["id"], "rating": 1}).json() is True


def test_invalid_vote():
    assert post("feedback", {"id": 1, "rating": 0}).status_code == 422


def test_fav():
    v = {"id": post().json()["id"]}
    assert post("favorite", v).json() and not post("favorite", v).json()


def test_models():
    assert len(c.get("/models").json()) >= 18


def test_stats():
    assert "votes" in c.get("/statistics", headers=h).json()


def test_time():
    t = time.perf_counter()
    assert post().status_code == 200 and time.perf_counter() - t < 15


def test_regression():
    assert post().json()["risk"] == post().json()["risk"]


def test_mock_url(monkeypatch):
    monkeypatch.setattr("backend.app.fetch", lambda u: "Earth orbits the Sun")
    assert (
        post("analyze-url", {"url": "https://science.nasa.gov/"}).json()["status"]
        == "supported"
    )
