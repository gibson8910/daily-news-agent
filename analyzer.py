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
1. 从以上新闻中选出今天最重要的20条新闻
2. 马来西亚新闻10条 + 国际新闻10条，严格各占一半
3. 涵盖不同类别：财经、科技AI、政治、政府、社会等，避免同一类别超过4条
4. 用中文写一篇完整的Facebook帖子

格式要求（严格按照以下格式）：

今日重磅消息【{today}】

🇲🇾 马来西亚

1. 💰 [新闻标题 — 包含关键数字、人名、结果，写得具体有信息量，15-25字]
2. 🏛️ [同上]
3. 🤖 [同上]
4. 💼 [同上]
5. 🌿 [同上]
6. 📊 [同上]
7. 🏥 [同上]
8. 🚗 [同上]
9. 🎓 [同上]
10. 🔥 [同上]

🌍 国际

11. 💰 [同上]
12. 🏛️ [同上]
13. 🤖 [同上]
14. 💼 [同上]
15. 🌏 [同上]
16. 🚀 [同上]
17. ⚡ [同上]
18. 🛢️ [同上]
19. 🎯 [同上]
20. 🔥 [同上]

💬 [一个引发读者互动的问题，轻松接地气]

[相关hashtag，中英混合，6-8个]

注意事项：
- 每条新闻只写一行标题，不要加段落说明
- 标题长度控制在30-50个字，写得详细具体
- 标题要包含：事件核心 + 关键数字或人名 + 结果或影响
- 根据新闻内容选择最合适的表情符号，不要硬套
- 语气直接，适合普通读者
- 直接输出帖子内容，不需要任何解释或前言"""

    message = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=2000,
        messages=[{"role": "user", "content": prompt}],
    )

    return message.content[0].text

