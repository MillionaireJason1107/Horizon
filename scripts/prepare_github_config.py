"""Prepare data/config.json for GitHub Actions runs.

Copies data/config.github.json to data/config.json and auto-adapts the webhook
payload to whichever platform URL is provided in HORIZON_WEBHOOK_URL (Feishu,
DingTalk, WeCom, Discord, Slack, Telegram, or generic). Disables webhook
cleanly when HORIZON_WEBHOOK_URL is unset or empty so GitHub Pages publishing
still succeeds.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from urllib.parse import urlparse


def adapt_webhook(config: dict, webhook_url: str) -> None:
    webhook = config.setdefault("webhook", {})
    url = webhook_url.strip()
    if not url:
        webhook["enabled"] = False
        return

    host = (urlparse(url).hostname or "").lower()
    webhook["enabled"] = True
    webhook["url_env"] = "HORIZON_WEBHOOK_URL"
    webhook["languages"] = ["zh"]

    if "feishu.cn" in host or "larksuite.com" in host:
        webhook["platform"] = "feishu"
        webhook["layout"] = "collapsible"
        webhook["fallback_layout"] = "markdown"
        return

    webhook["platform"] = "generic"
    webhook["layout"] = "markdown"
    webhook["fallback_layout"] = "markdown"

    if "dingtalk.com" in host:
        webhook["delivery"] = "summary_and_items"
        webhook["overview_position"] = "first"
        webhook["request_body"] = {
            "msgtype": "markdown",
            "markdown": {
                "title": "Horizon #{message_title}",
                "text": "### Horizon #{message_title}\n\n#{summary?limit=3500&split=---}",
            },
        }
    elif "qyapi.weixin.qq.com" in host:
        webhook["delivery"] = "summary_and_items"
        webhook["overview_position"] = "first"
        webhook["request_body"] = {
            "msgtype": "markdown",
            "markdown": {
                "content": "### #{message_title}\n\n#{summary?limit=3500&split=---}",
            },
        }
    elif "discord.com" in host or "discordapp.com" in host:
        webhook["delivery"] = "summary_and_items"
        webhook["overview_position"] = "first"
        webhook["request_body"] = {
            "content": "**#{message_title}**\n\n#{summary?limit=1850&split=---}",
        }
    elif "hooks.slack.com" in host:
        webhook["delivery"] = "summary_and_items"
        webhook["overview_position"] = "first"
        webhook["request_body"] = {
            "text": "*#{message_title}*\n\n#{summary?limit=3500&split=---}",
        }
    elif "api.telegram.org" in host:
        webhook["delivery"] = "summary_and_items"
        webhook["overview_position"] = "first"
        body: dict[str, object] = {
            "text": "#{message_title}\n\n#{summary?limit=3800&split=---}",
            "disable_web_page_preview": True,
        }
        chat_id = os.getenv("HORIZON_TELEGRAM_CHAT_ID", "").strip()
        if chat_id:
            body["chat_id"] = chat_id
        webhook["request_body"] = body
    else:
        webhook["delivery"] = "summary_and_items"
        webhook["overview_position"] = "first"
        webhook["request_body"] = {
            "text": "#{message_title}\n\n#{summary?limit=3500&split=---}",
        }


def main() -> None:
    repo_root = Path(__file__).resolve().parents[1]
    src = repo_root / "data" / "config.github.json"
    dst = repo_root / "data" / "config.json"

    config = json.loads(src.read_text(encoding="utf-8"))
    adapt_webhook(config, os.getenv("HORIZON_WEBHOOK_URL", ""))

    dst.write_text(
        json.dumps(config, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    status = "enabled" if config["webhook"].get("enabled") else "disabled (no HORIZON_WEBHOOK_URL secret)"
    print(f"Prepared {dst} (webhook: {status})")


if __name__ == "__main__":
    main()
