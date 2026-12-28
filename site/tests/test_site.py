from pathlib import Path

def test_news_section_exists():
    html = Path("site/index.html").read_text(encoding="utf-8")
    assert 'id="news"' in html
    assert html.count("<article") >= 3
    assert '<time datetime="' in html
