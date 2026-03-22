import feedparser
from datetime import datetime, timedelta, timezone
from typing import List, Dict

FEEDS = [
    # 🇲🇾 Malaysia
    {"url": "https://www.thestar.com.my/rss/News/Nation/", "source": "The Star", "category": "🇲🇾 大马"},
    {"url": "https://www.freemalaysiatoday.com/feed/", "source": "Free Malaysia Today", "category": "🇲🇾 大马"},
    {"url": "https://www.nst.com.my/rss/news", "source": "NST", "category": "🇲🇾 大马"},
    {"url": "https://www.malaymail.com/feed", "source": "Malay Mail", "category": "🇲🇾 大马"},

    # 💰 Finance
    {"url": "https://feeds.reuters.com/reuters/businessNews", "source": "Reuters Business", "category": "💰 财经"},
    {"url": "https://www.cnbc.com/id/100003114/device/rss/rss.html", "source": "CNBC", "category": "💰 财经"},
    {"url": "https://feeds.marketwatch.com/marketwatch/topstories/", "source": "MarketWatch", "category": "💰 财经"},

    # 🤖 AI / Tech
    {"url": "https://techcrunch.com/feed/", "source": "TechCrunch", "category": "🤖 科技AI"},
    {"url": "https://www.theverge.com/rss/index.xml", "source": "The Verge", "category": "🤖 科技AI"},
    {"url": "https://venturebeat.com/feed/", "source": "VentureBeat", "category": "🤖 科技AI"},

    # 🏛️ Politics / Government
    {"url": "https://feeds.bbci.co.uk/news/politics/rss.xml", "source": "BBC Politics", "category": "🏛️ 政治"},
    {"url": "https://rss.nytimes.com/services/xml/rss/nyt/Politics.xml", "source": "NYT Politics", "category": "🏛️ 政治"},

    # 🌍 Global
    {"url": "https://feeds.bbci.co.uk/news/world/rss.xml", "source": "BBC World", "category": "🌍 全球"},
    {"url": "https://www.aljazeera.com/xml/rss/all.xml", "source": "Al Jazeera", "category": "🌍 全球"},
    {"url": "https://feeds.reuters.com/reuters/topNews", "source": "Reuters", "category": "🌍 全球"},
]


def fetch_news(hours_back: int = 24) -> List[Dict]:
    articles = []
    cutoff = datetime.now(timezone.utc) - timedelta(hours=hours_back)

    for feed_info in FEEDS:
        try:
            feed = feedparser.parse(feed_info["url"])
            count = 0
            for entry in feed.entries:
                if count >= 8:
                    break

                # Parse published date
                published = None
                if hasattr(entry, "published_parsed") and entry.published_parsed:
                    try:
                        published = datetime(*entry.published_parsed[:6], tzinfo=timezone.utc)
                    except Exception:
                        pass

                # Skip articles older than cutoff
                if published and published < cutoff:
                    continue

                title = entry.get("title", "").strip()
                summary = entry.get("summary", entry.get("description", "")).strip()

                # Clean up summary (remove HTML tags roughly)
                import re
                summary = re.sub(r"<[^>]+>", "", summary)[:600]

                if not title:
                    continue

                articles.append({
                    "title": title,
                    "summary": summary,
                    "url": entry.get("link", ""),
                    "source": feed_info["source"],
                    "category": feed_info["category"],
                    "published": published.isoformat() if published else "",
                })
                count += 1

        except Exception as e:
            print(f"⚠️  Error fetching {feed_info['source']}: {e}")

    print(f"📡 Total articles collected: {len(articles)}")
    return articles
