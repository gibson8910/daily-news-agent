import anthropic
import os
from datetime import datetime
from typing import List, Dict


def analyze_and_write(articles: List[Dict]) -> str:
    client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

    # Format all articles for Claude
    articles_text = ""
    for i, article in enumerate(articles, 1):
        articles_text += f"""
[{i}] {article['category']} | {article['source']}
标题: {article['title']}
摘要: {article['summary']}
---"""

    today = datetime.now().strftime("%Y年%m月%d日")

    prompt = f"""你是一位专业的中文新闻编辑，专为马来西亚华人Facebook读者撰写每日新闻摘要。

以下是今天从多个来源收集的新闻：

{articles_text}

任务：
1. 从以上新闻中选出今天最重要的10条新闻
2. 马来西亚新闻和国际新闻各占约一半（5条大马 + 5条全球）
3. 涵盖不同类别：财经、科技AI、政治、政府、社会等，避免同一类别超过3条
4. 用中文写一篇完整的Facebook帖子

格式要求：

📰 今日十大新闻 | {today}

━━━━━━━━━━━━━━━━
🇲🇾 大 马
━━━━━━━━━━━━━━━━

（5条大马新闻，每条格式如下）

[编号]. [表情符号] [新闻标题，一句话精准概括]

[3-4句话详细说明，包含：
- 具体发生了什么事
- 关键人物、数字、地点
- 这件事为什么重要
- 接下来会有什么影响或走向]

━━━━━━━━━━━━━━━━
🌍 国 际
━━━━━━━━━━━━━━━━

（5条国际新闻，同上格式）

━━━━━━━━━━━━━━━━

💬 [一个引发读者互动的问题，轻松接地气]

[相关hashtag，中英混合，6-8个]

注意事项：
- 语气专业但易读，适合普通读者，不要太学术
- 每条新闻说明要有实质内容，不要空泛
- 数字、人名、机构名要准确
- 直接输出帖子内容，不需要任何解释或前言"""

    message = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=3000,
        messages=[{"role": "user", "content": prompt}],
    )

    return message.content[0].text
