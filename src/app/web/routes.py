from pathlib import Path

from fastapi import APIRouter
from fastapi.responses import HTMLResponse


router = APIRouter(tags=["pages"])


def _read_index_html() -> str:
    base_dir = Path(__file__).resolve().parents[2]
    index_path = base_dir / "static" / "index.html"
    if index_path.exists():
        return index_path.read_text(encoding="utf-8")
    return """<!doctype html>
<html lang="zh-CN">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>ZE Platform</title>
    <link rel="stylesheet" href="/static/app.css" />
  </head>
  <body>
    <main style="max-width: 900px; margin: 40px auto; padding: 0 16px;">
      <h1>ZE Platform</h1>
      <p>后端与页面同服务部署，页面路由：/，API：/api/v1。</p>
    </main>
  </body>
</html>
"""


@router.get("/", response_class=HTMLResponse)
def index():
    return _read_index_html()

