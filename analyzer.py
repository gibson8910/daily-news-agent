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

    prompt = f"""你是一位专业的中文财经新闻编辑，专为马来西亚华人Facebook读者撰写每日新闻摘要。
风格参考：企业加马 Facebook 页面 — 内容详细、有数字、有人名、有背景、口吻专业但易读。

以下是今天从多个来源收集的新闻：

{articles_text}

任务：
1. 从以上新闻中选出今天最重要的20条新闻
2. 国际新闻10条 + 马来西亚新闻10条
3. 涵盖财经、科技AI、政治、企业、社会等不同类别

格式要求（严格按照以下格式）：

【{today} 早晨重大新闻】

🌍 國際

1️⃣ [3-5句话详细报道。第一句说核心事件，后面补充背景、关键数字、人名、影响。把重要关键词加上#号，例如 #Meta #美联储 #降息。结尾加句点。]
.
2️⃣ [同上]
.
3️⃣ [同上]
.
（继续至10️⃣）

🇲🇾 國內

1️⃣ [同上格式]
.
（继续至10️⃣）

#每日新闻 #马来西亚 #国际财经 #科技 [再加2-3个相关tag]

注意事项：
- 每条新闻写3-5句，有实质内容，不要空泛
- 必须包含具体数字、百分比、人名、公司名
- 关键词加#号（内嵌在句子里，不是放在结尾）
- 每条新闻后面加一个句点和空行
- 编号用emoji：1️⃣ 2️⃣ 3️⃣ 4️⃣ 5️⃣ 6️⃣ 7️⃣ 8️⃣ 9️⃣ 🔟
- 直接输出帖子内容，不需要任何解释或前言"""

    message = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=2000,
        messages=[{"role": "user", "content": prompt}],
    )

    return message.content[0].text
