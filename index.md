---
layout: default
title: 每日海外情报雷达
---

# Horizon 海外情报雷达

<div id="lang-zh" class="lang-section" markdown="1">

基于 [Horizon](https://github.com/MillionaireJason1107/Horizon) 构建的个人海外一手情报站，每日由 Gemini 自动抓取、去重、打分与提炼：

- **海外 AI 大V与前沿硬件**：顶级 AI 实验室与博主、AI 硬件/芯片/机器人、Hacker News & Reddit 一线热评
- **海外认知差与变现机会**：Product Hunt、YC、独立开发与微 SaaS 盈利复盘、出海选品与变现思路
- **劲爆医疗与生命科学突破**：STAT News、Nature、生物医药与抗衰老重磅临床进展

## 每日速递 <a class="rss-icon" href="{{ '/feed-zh.xml' | relative_url }}" aria-label="订阅中文"><svg viewBox="0 0 448 512" xmlns="http://www.w3.org/2000/svg"><path fill="currentColor" d="M128.081 415.959c0 35.369-28.672 64.041-64.041 64.041S0 451.328 0 415.959s28.672-64.041 64.041-64.041 64.04 28.673 64.04 64.041zm175.66 47.25c-8.354-154.6-132.185-278.587-286.95-286.95C7.656 175.765 0 183.105 0 192.253v48.069c0 8.415 6.49 15.472 14.887 16.018 111.832 7.284 201.473 96.702 208.772 208.772.547 8.397 7.604 14.887 16.018 14.887h48.069c9.149.001 16.489-7.655 15.995-16.79zm144.249.288C439.596 229.677 251.465 40.445 16.503 32.01 7.473 31.686 0 38.981 0 48.016v48.068c0 8.625 6.835 15.645 15.453 15.999 191.179 7.839 344.627 161.316 352.465 352.465.353 8.618 7.373 15.453 15.999 15.453h48.068c9.034-.001 16.329-7.474 16.005-16.504z"/></svg></a>

<ul>
  {% assign zh_posts = site.posts | where: "lang", "zh" %}
  {% for post in zh_posts limit:30 %}
    <li>
      <a href="{{ post.url | relative_url }}">{{ post.date | date: "%Y-%m-%d" }}</a>
    </li>
  {% else %}
    <li><em>暂无日报，前往 GitHub Actions 手动运行一次即可生成首期内容</em></li>
  {% endfor %}
</ul>

</div>
