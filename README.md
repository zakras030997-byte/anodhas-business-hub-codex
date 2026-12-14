# ANODHAS Business Hub for Codex

![ANODHAS Business Hub — Codex, MCP, macOS](assets/business-hub-cover.jpg)

## Business Hub for ChatGPT and MCP clients · 0.1.25

[Инструкция на русском](hosted/README.md) · [Plugin ZIP](hosted/anodhas-business-hub-chatgpt-0.1.25.zip) · [Skill ZIP](hosted/anodhas-business-hub-skill-0.1.25.zip) · [Checksums](hosted/SHA256SUMS)

To connect your assistant to the hosted CRM, copy the [setup request](hosted/connect.txt) into a compatible client. Sign in through Business Hub and select your project. The plugin bundles the skill and remote MCP configuration. For direct MCP use, connect to `https://anodhas.com/business-hub/mcp` and use the standalone skill.

The [client source](hosted/plugin/) and [offline build script](hosted/build.py) are available under MIT. The CRM backend is a separate hosted service. A Business Hub account and project access are required. Run `python3 hosted/build.py --check` to verify both packages from source.

## Local Codex plugin for macOS

A local Codex plugin that connects an existing ANODHAS Business Hub installation on macOS over MCP (stdio). It exposes 24 tools across six business modules, including pricing, discounts, supplier comparison, cash forecasts, delivery planning, and order drafts.

The local integration includes the marketplace manifest, plugin manifest, and launcher. Running the plugin requires the separately installed ANODHAS Business Hub preproduction runtime. The launcher uses the existing local SQLite database and Obsidian preproduction cards.

## ChatGPT Sites

[Business Hub Setup for ChatGPT Sites](sites/README.md) is a separate preview package with 37 server tools. Its data store is independent of the local Codex installation.

## Install the local Codex plugin

From the root of a local clone:

```sh
codex plugin marketplace add "$PWD"
codex plugin add business-hub@anodhas-local
```

Then open a new Codex chat. The MCP server is named `anodhas_business_core`. On an installation that already registers this server manually, back up the original configuration before replacing that registration with the plugin.

The launcher expects the hub runtime under `~/Library/Application Support/ANODHAS/BusinessHub-Preproduction`. The default cards directory is under `~/Documents/Obsidian/Codex-Operational-Vault/20_Operational/Производственный бизнес/Предпродакшен`. To use a different preproduction layout, adjust the launcher before installing from your local copy.

## Verified on macOS

A clean Codex session discovered the installed MCP server, read a saved calculation draft, and ran a fresh discount calculation. MCP discovery returned 24 tools. Goods receipt and payment reconciliation were separately exercised in preproduction using synthetic evidence documents. The payment workflow records evidence of a completed payment.

[Portfolio case study in Russian](PORTFOLIO.md)

The plugin source is available under the [MIT License](LICENSE).
