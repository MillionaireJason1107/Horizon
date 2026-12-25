# 个人海外情报雷达部署与使用指南

本仓库已预置好：
- **AI 模型**：Google Gemini（主模型 `gemini-helium`，自动回退 `gemini-3.5-flash-lite`）
- **三大专属 Profile**：
  1. `profiles/ai-alpha` — 海外 AI 大V与前沿硬件（含认知差与选题/变现切入）
  2. `profiles/alpha-monetization` — 海外认知差与变现机会（独立开发/微 SaaS/Product Hunt/出海选品）
  3. `profiles/biotech-breakthrough` — 劲爆医疗与生命科学突破（严格标注临床阶段与传播/产业视角）
- **定时任务**：每天 **07:00（北京时间 / 香港时间，UTC 23:00）** 自动抓取并发布到 GitHub Pages + Webhook 推送

## 只需完成以下 3 步即可上线

### 第 1 步：添加 GitHub Secrets（必填 `GOOGLE_API_KEY`）

打开仓库的 **Settings → Secrets and variables → Actions → New repository secret**：

| Secret 名称 | 是否必填 | 说明 |
|---|---|---|
| `GOOGLE_API_KEY` | **必填** | 前往 [Google AI Studio](https://aistudio.google.com/apikey) 免费创建的 Gemini API Key |
| `HORIZON_WEBHOOK_URL` | 选填 | 飞书 / 钉钉 / 企业微信 / Discord / Slack / Telegram 机器人 Webhook 地址（脚本会根据域名自动适配推送格式；不填则只发布网页日报，不会报错） |
| `HORIZON_TELEGRAM_CHAT_ID` | 选填 | 仅当你使用 Telegram `sendMessage` Webhook 且 URL 未带 `chat_id` 时填写 |

> **飞书 / 钉钉机器人提示**：如果开启了「自定义关键词」安全校验，请把关键词设为 `Horizon`。

### 第 2 步：首次运行工作流（生成 `gh-pages` 分支）

1. 打开仓库顶部的 **Actions** 标签页（如提示启用 Workflows，点击绿色按钮启用）
2. 左侧选择 **Daily Horizon Summary**
3. 点击右侧 **Run workflow → Run workflow**，等待约 3–5 分钟跑完首期日报

### 第 3 步：开启 GitHub Pages（获得固定日报网址）

首期工作流跑完后，会自动生成 `gh-pages` 分支：
1. 打开仓库的 **Settings → Pages**
2. **Source** 选择 `Deploy from a branch`
3. **Branch** 选择 `gh-pages` / `/ (root)`，点击 **Save**
4. 1–2 分钟后即可访问你的专属日报网站：`https://millionairejason1107.github.io/Horizon/`
