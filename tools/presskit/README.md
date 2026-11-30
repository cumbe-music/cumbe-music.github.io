# Press kit

Genera los PDF de `public/presskit/` (es, en, de).

- Textos: `content.py`
- Diseño y render: `build.py` (Python + Playwright + Chrome)

```bash
pip install playwright && playwright install chromium
python3 tools/presskit/build.py   # escribe los PDF en tools/presskit/out/; cópialos luego a public/presskit/
```
