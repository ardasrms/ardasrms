from sqlalchemy import *

meta = MetaData()


def table(name, *fields):
    return Table(name, meta, Column("id", Integer, primary_key=True), *fields)


def field(name, typ=Text):
    return Column(name, typ, nullable=False)


def ref(name, t):
    return Column(name, Integer, ForeignKey(t.name + ".id"), nullable=False, index=True)


users = table(
    "users",
    Column("email", String(200), unique=True, nullable=False),
    field("password"),
)
sources = table("news_sources", field("url"))
categories = table(
    "categories", Column("name", String(100), unique=True, nullable=False)
)
models = table("models", Column("name", String(100), unique=True, nullable=False))
metrics = table("model_metrics", ref("model_id", models), field("metrics"))
news = table(
    "news", ref("source_id", sources), ref("category_id", categories), field("body")
)
pred = table(
    "predictions",
    ref("news_id", news),
    ref("model_id", models),
    field("risk", Float),
    field("result"),
    CheckConstraint("risk BETWEEN 0 AND 1"),
)
history = table(
    "analysis_history",
    ref("user_id", users),
    ref("prediction_id", pred),
    field("created"),
    field("favorite", Boolean),
)
feedback = table(
    "feedback",
    ref("analysis_id", history),
    field("rating", Integer),
    CheckConstraint("rating IN (-1,1)"),
)
chat = table(
    "chat_history", ref("analysis_id", history), field("question"), field("answer")
)
evidence = table(
    "evidence", ref("analysis_id", history), field("url"), field("statement")
)
reports = table("reports", ref("analysis_id", history), field("created"))
logs = table("system_logs", field("event"), field("created"))
