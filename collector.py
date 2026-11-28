import json, os, re, hashlib
from datetime import datetime, timezone
import feedparser
import requests

ROOT = os.path.dirname(__file__)
DATA = os.path.join(ROOT, "site", "data.json")
SOURCES = os.path.join(ROOT, "sources.json")
KEYWORDS = ["予約", "抽選", "再販", "受注", "販売開始", "再入荷", "発売", "受付開始"]

def load_json(path, default):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default

def main():
    config = load_json(SOURCES, {"feeds": []})
    data = load_json(DATA, {"updated_at": None, "items": []})
    known = {x.get("id") for x in data.get("items", [])}
    added = []
    for url in config.get("feeds", []):
        if not isinstance(url, str) or not url.startswith(("https://", "http://")):
            continue
        try:
            feed = feedparser.parse(url)
            for entry in feed.entries[:100]:
                title = str(entry.get("title", "")).strip()
                summary = re.sub("<[^>]+>", " ", str(entry.get("summary", "")))
                text = (title + " " + summary).strip()
                if not any(k in text for k in KEYWORDS):
                    continue
                link = str(entry.get("link", ""))
                uid = str(entry.get("id") or link or title)
                item_id = hashlib.sha256(uid.encode()).hexdigest()[:16]
                if item_id in known:
                    continue
                item = {
                    "id": item_id, "title": title or "タイトル未取得",
                    "summary": summary[:500], "url": link,
                    "source": url, "published": str(entry.get("published", "")),
                    "type": "公開フィード情報", "price_note": "価格・利益は未確認"
                }
                added.append(item); known.add(item_id)
        except Exception as e:
            print("Feed error:", url, str(e))
    data["items"] = (added + data.get("items", []))[:500]
    data["updated_at"] = datetime.now(timezone.utc).isoformat()
    os.makedirs(os.path.dirname(DATA), exist_ok=True)
    with open(DATA, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    webhook = os.getenv("DISCORD_WEBHOOK_URL")
    if webhook and added:
        lines = ["**Resale Hunter：新着情報**"]
        for x in added[:10]:
            lines.append(f"• {x['title']}\n{x['url']}")
        try:
            requests.post(webhook, json={"content": "\n".join(lines)[:1900]}, timeout=15).raise_for_status()
        except Exception as e:
            print("Discord notification failed:", e)
    print(f"Added {len(added)} items")

if __name__ == "__main__":
    main()
