import http.client, ssl, socket, ipaddress, os
from urllib.parse import urlsplit
from bs4 import BeautifulSoup


def fetch(url):
    u = urlsplit(url)
    if (
        u.scheme != "https"
        or u.hostname
        not in os.getenv("HOSTS", "science.nasa.gov,www.nasa.gov,www.bbc.com").split(
            ","
        )
        or u.username is not None
        or u.port not in (443, None)
        or "\\" in url
    ):
        raise ValueError("URL")
    ip = socket.gethostbyname(u.hostname)
    if not ipaddress.ip_address(ip).is_global:
        raise ValueError("IP")
    c = http.client.HTTPSConnection(
        u.hostname, timeout=6, context=ssl.create_default_context()
    )
    c._create_connection = lambda addr, *args, **kwargs: socket.create_connection(
        (ip, 443), 6
    )
    try:
        c.request(
            "GET",
            (u.path or "/") + ("?" + u.query if u.query else ""),
            headers={"User-Agent": "TruthLens/1.0"},
        )
        r = c.getresponse()
        if r.status != 200 or r.headers.get_content_type() != "text/html":
            raise ValueError("HTML")
        data = r.read(1500001)
        if len(data) > 1500000:
            raise ValueError("size")
        soup = BeautifulSoup(data, "html.parser")
        return " ".join(
            x.get_text(" ", strip=True) for x in soup.select("h1, article p,main p")
        )[:10000]
    finally:
        c.close()
