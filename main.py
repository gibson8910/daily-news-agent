import sys
from collector import fetch_news
from analyzer import analyze_and_write
from telegram_sender import send_to_telegram


def main():
    print("=" * 40)
    print("📰 Daily News Agent Starting...")
    print("=" * 40)

    # Step 1: Collect news
    print("\n📡 Step 1: Fetching news from all sources...")
    articles = fetch_news(hours_back=24)

    if not articles:
        print("❌ No articles collected. Exiting.")
        sys.exit(1)

    print(f"✅ Collected {len(articles)} articles\n")

    # Step 2: Analyze and generate post
    print("🤖 Step 2: Claude is analyzing and writing the post...")
    post = analyze_and_write(articles)
    print("✅ Post generated\n")

    # Step 3: Send to Telegram
    print("📱 Step 3: Sending to Telegram...")
    send_to_telegram(post)

    # Step 4: Print to console (for GitHub Actions log)
    print("\n" + "=" * 40)
    print("📋 GENERATED POST:")
    print("=" * 40)
    print(post)
    print("=" * 40)
    print("\n✅ Done! Check your Telegram.")


if __name__ == "__main__":
    main()
