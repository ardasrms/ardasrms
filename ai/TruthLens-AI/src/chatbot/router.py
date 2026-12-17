import os, httpx


def route(question):
    url = os.getenv("LLM_URL")
    if not url:
        return question
    try:
        payload = {
            "model": os.environ["LLM_MODEL"],
            "messages": [
                {
                    "role": "system",
                    "content": "Classify intent with exactly one word: summary, similar, how, source, cues.",
                },
                {"role": "user", "content": question},
            ],
            "temperature": 0,
        }
        key = os.getenv("LLM_KEY")
        res = httpx.post(
            url,
            json=payload,
            headers={"Authorization": "Bearer " + key} if key else {},
            timeout=8,
        )
        label = res.json()["choices"][0]["message"]["content"].strip().lower()
        if label in ("summary", "similar", "how", "source", "cues"):
            return label
    except (ValueError, KeyError, IndexError, httpx.HTTPError, TypeError):
        pass
    return question
