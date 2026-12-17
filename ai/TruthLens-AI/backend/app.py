import os, time, json, hashlib, secrets, logging, io, collections, threading
from pathlib import Path
from datetime import datetime, timezone
import jwt
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Depends, Request, Response
from fastapi.responses import FileResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer
from pydantic import BaseModel, Field, ConfigDict
from typing import Literal
from database.schema import *
from src.prediction.core import analyze, get
from src.chatbot.lens import answer
from src.chatbot.router import route
from backend.fetch import fetch

load_dotenv()
engine = create_engine(os.getenv("DATABASE_URL", "sqlite:///truth.db"))
if engine.dialect.name == "sqlite":

    @event.listens_for(engine, "connect")
    def enable(db, _):
        db.execute("PRAGMA foreign_keys=ON")


meta.create_all(engine)


def registry():
    return [
        json.loads(p.read_text())
        for p in sorted(Path("reports").glob("*_*.json"))
        if not p.stem.endswith("_data")
        and p.stem.split("_")[0] in ("tr", "en", "liar")
        and "model" in json.loads(p.read_text())
    ]


with engine.begin() as c:
    for row in registry():
        label = row["lang"] + " / " + row["model"]
        if not c.scalar(select(models.c.id).where(models.c.name == label)):
            mid = c.execute(models.insert().values(name=label)).inserted_primary_key[0]
            c.execute(metrics.insert().values(model_id=mid, metrics=json.dumps(row)))
    for k in ["General", "Science", "Sport", "Health", "Economy", "Politics"]:
        if not c.scalar(select(categories.c.id).where(categories.c.name == k)):
            c.execute(categories.insert().values(name=k))
secret = os.getenv("JWT_SECRET") or secrets.token_hex(40)
app = FastAPI(title="TruthLens AI", version="1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv("ORIGINS", "http://127.0.0.1:8000").split(","),
    allow_headers=["Authorization", "Content-Type"],
    allow_methods=["GET", "POST"],
)
hits = collections.defaultdict(collections.deque)
lock = threading.Lock()


@app.middleware("http")
async def limit(req: Request, call):
    now = time.monotonic()
    with lock:
        q = hits[req.client.host]
        while q and now - q[0] > 60:
            q.popleft()
        if len(q) >= 120:
            return JSONResponse({"detail": "Rate limit"}, 429)
        q.append(now)
    if int(req.headers.get("content-length", "0")) > 600000:
        return JSONResponse({"detail": "Size"}, 413)
    r = await call(req)
    logging.getLogger("uvicorn.error").info(
        "%s %s %s", req.method, req.url.path, r.status_code
    )
    return r


def now():
    return datetime.now(timezone.utc).isoformat()


class Input(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")


class Auth(Input):
    email: str = Field(pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$", max_length=200)
    password: str = Field(min_length=8, max_length=128)


class Item(Input):
    text: str = Field(min_length=3, max_length=10000)
    lang: Literal["auto", "tr", "en"] = "auto"
    mode: Literal["text", "title", "claim"] = "text"


class Link(Input):
    url: str = Field(max_length=1500)
    lang: Literal["auto", "tr", "en"] = "auto"


class Id(Input):
    id: int = Field(gt=0)


class Vote(Id):
    rating: Literal[1, -1]


class Ask(Id):
    question: str = Field(min_length=1, max_length=500)
    lang: Literal["en", "tr"] = "tr"


def digest(p, s):
    return hashlib.scrypt(p.encode(), salt=bytes.fromhex(s), n=16384, r=8, p=1).hex()


def user(token=Depends(HTTPBearer())):
    try:
        return int(
            jwt.decode(
                token.credentials,
                secret,
                algorithms=["HS256"],
                options={"require": ["exp", "sub"]},
            )["sub"]
        )
    except Exception:
        raise HTTPException(401, "Token")


@app.get("/")
def home():
    return FileResponse("frontend/index.html")


@app.get("/health")
def health():
    with engine.connect() as c:
        c.execute(text("select 1"))
    return {"ok": all(Path("models/" + l + ".txt").exists() for l in ("tr", "liar"))}


@app.get("/models")
def scores():
    return registry()


@app.post("/register")
def register(a: Auth):
    s = secrets.token_hex(16)
    try:
        with engine.begin() as c:
            c.execute(
                users.insert().values(
                    email=a.email.lower(), password=s + ":" + digest(a.password, s)
                )
            )
    except exc.IntegrityError:
        raise HTTPException(409, "Email")
    return login(a)


@app.post("/login")
def login(a: Auth):
    with engine.connect() as c:
        u = c.execute(select(users).where(users.c.email == a.email.lower())).first()
    if not u or not secrets.compare_digest(
        u.password.split(":")[1], digest(a.password, u.password.split(":")[0])
    ):
        raise HTTPException(401, "Login")
    return {
        "token": jwt.encode(
            {"sub": str(u.id), "exp": int(time.time()) + 28800},
            secret,
            algorithm="HS256",
        ),
        "email": u.email,
    }


def records(c, uid, id=None):
    stmt = select(history, pred.c.result).join(pred).where(history.c.user_id == uid)
    if id:
        stmt = stmt.where(history.c.id == id)
    rows = [
        dict(json.loads(x.result), id=x.id, created=x.created, favorite=x.favorite)
        for x in c.execute(stmt.order_by(history.c.id.desc()).limit(500))
    ]
    if id and not rows:
        raise HTTPException(404, "Analysis")
    return rows


@app.get("/history")
def past(uid=Depends(user)):
    with engine.connect() as c:
        return records(c, uid)


def save(a, uid, url=""):
    with engine.connect() as c:
        old = [
            r.text if hasattr(r, "text") else r["text"] for r in records(c, uid)[:100]
        ]
    try:
        r = analyze(a.text, a.lang, old, a.mode)
    except FileNotFoundError:
        raise HTTPException(503, "Model unavailable")
    except ValueError:
        raise HTTPException(422, "Text")
    r["url"] = url
    with engine.begin() as c:

        def add(tab, **kw):
            return c.execute(tab.insert().values(**kw)).inserted_primary_key[0]

        sid = add(sources, url=url)
        nid = add(
            news,
            body=r["text"],
            source_id=sid,
            category_id=c.scalar(
                select(categories.c.id).where(categories.c.name == r["category"])
            ),
        )
        pid = add(
            pred,
            news_id=nid,
            risk=r["risk"],
            result=json.dumps(r),
            model_id=c.scalar(select(models.c.id).where(models.c.name == r["model"])),
        )
        i = add(history, user_id=uid, prediction_id=pid, created=now(), favorite=False)
        for e in r["sources"]:
            add(evidence, analysis_id=i, url=e["url"], statement=e["text"])
        add(logs, event="analysis", created=now())
        return records(c, uid, i)[0]


@app.post("/predict")
@app.post("/analyze")
def predict(a: Item, uid=Depends(user)):
    return save(a, uid)


@app.post("/analyze-url")
def url(a: Link, uid=Depends(user)):
    try:
        item = Item(text=fetch(a.url), lang=a.lang)
    except Exception:
        raise HTTPException(422, "URL / HTML")
    return save(item, uid, a.url)


@app.post("/batch-predict")
def batch(items: list[Item], uid=Depends(user)):
    if not 1 <= len(items) <= 25:
        raise HTTPException(422, "1–25")
    return [save(a, uid) for a in items]


@app.post("/favorite")
def favorite(a: Id, uid=Depends(user)):
    with engine.begin() as c:
        r = records(c, uid, a.id)[0]
        c.execute(
            history.update()
            .where(history.c.id == a.id)
            .values(favorite=not r["favorite"])
        )
        return not r["favorite"]


@app.post("/feedback")
def vote(a: Vote, uid=Depends(user)):
    with engine.begin() as c:
        records(c, uid, a.id)
        c.execute(feedback.insert().values(analysis_id=a.id, rating=a.rating))
        return True


@app.post("/chat")
def ask(a: Ask, uid=Depends(user)):
    with engine.begin() as c:
        r = records(c, uid, a.id)[0]
        ans = answer(route(a.question), r, a.lang == "en")
        c.execute(
            chat.insert().values(analysis_id=a.id, question=a.question, answer=ans)
        )
        return {"answer": ans}


@app.get("/chats")
def chats(uid=Depends(user)):
    with engine.connect() as c:
        return [
            dict(x)
            for x in c.execute(
                select(chat)
                .join(history)
                .where(history.c.user_id == uid)
                .order_by(chat.c.id.desc())
                .limit(200)
            ).mappings()
        ]


@app.get("/statistics")
def stats(uid=Depends(user)):
    with engine.connect() as c:
        return {
            "analyses": c.scalar(
                select(func.count())
                .select_from(history)
                .where(history.c.user_id == uid)
            ),
            "votes": [
                list(i)
                for i in c.execute(
                    select(feedback.c.analysis_id, feedback.c.rating)
                    .join(history)
                    .where(history.c.user_id == uid)
                )
            ],
        }


@app.get("/admin")
def admin(uid=Depends(user)):
    with engine.connect() as c:
        if c.scalar(select(users.c.email).where(users.c.id == uid)) != os.getenv(
            "ADMIN_EMAIL"
        ):
            raise HTTPException(403, "Admin")
        return {
            t.name: c.scalar(select(func.count()).select_from(t))
            for t in [users, history, feedback, chat, logs, reports]
        }


@app.get("/report/{id}")
def report(id: int = __import__("fastapi").Path(gt=0), uid=Depends(user)):
    from reportlab.pdfgen.canvas import Canvas
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    import textwrap

    with engine.begin() as c:
        r = records(c, uid, id)[0]
        c.execute(reports.insert().values(analysis_id=id, created=now()))
    b = io.BytesIO()
    doc = Canvas(b)
    pdfmetrics.registerFont(TTFont("D", "assets/DejaVuSans.ttf"))
    doc.setFont("D", 23)
    doc.drawString(42, 775, "TruthLens AI   /   " + str(id))
    y = 735
    doc.setFont("D", 11)
    for v in [
        r["created"],
        r["model"],
        "Risk  %.1f%%   •   %s" % (100 * r["risk"], r["status"]),
        "Tahmin kanıt değildir. Prediction is not proof.",
        r["summary"],
        " • ".join(r["flags"]),
        str(r["impact"]),
    ] + [e["url"] for e in r["sources"]]:
        for line in textwrap.wrap(v, 72)[:10]:
            doc.drawString(42, y, line)
            y -= 17
        y -= 12
    doc.save()
    return Response(b.getvalue(), media_type="application/pdf")
