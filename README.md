# Hukkas — AI Airdrop Hunter Bot

Hukkas adalah bot Telegram berbasis AI untuk automated airdrop hunting. Dirancang untuk memburu airdrop crypto dengan analisis real-time, task automation, dan multi-wallet management.

## Fitur Utama

- 🔍 **Real-time Airdrop Analysis** — Cek legitimasi, value, requirement, deadline setiap airdrop baru
- 🤖 **Task Automation** — Auto-claim faucet, swap, quest completion
- 💰 **Multi-Wallet Management** — Generate & manage wallet burners untuk setiap airdrop
- 📊 **Portfolio Tracker** — Monitor balance & progress di setiap chain
- ⚡ **Smart Routing** — Auto-detect chain terbaik untuk gas optimization
- 🔐 **Security First** — Encrypted wallet storage, no private key exposure

## Tech Stack

- **Runtime:** Python 3.11+
- **Bot Framework:** python-telegram-bot
- **Web3:** ethers.js v6, web3.py
- **Database:** SQLite
- **Proxy:** MangoProxy (residential rotasi)
- **Captcha Solver:** 2captcha API

## Quick Start

```bash
# Clone repo
git clone https://github.com/9dccop/hukkas.git
cd hukkas

# Install dependencies
pip install -r requirements.txt

# Setup environment
cp .env.example .env
# Edit .env dengan API keys

# Run
python bot.py
```

## Project Structure

```
hukkas/
├── bot.py              # Main Telegram bot
├── airdrop/            # Airdrop analysis engine
│   ├── analyzer.py     # Real-time airdrop checker
│   ├── tasks.py        # Task automation
│   └── tracker.py      # Progress tracker
├── wallet/             # Wallet management
│   ├── manager.py      # Multi-wallet ops
│   └── security.py     # Encrypted storage
├── chain/              # Chain interaction
│   ├── evm.py          # Ethereum/BSC/Polygon
│   └── solana.py       # Solana support
├── config/             # Configuration
├── data/               # SQLite database
└── requirements.txt
```

## Supported Chains

- Ethereum
- BSC
- Polygon
- Arbitrum
- Base
- Optimism
- Solana
- TON

## License

MIT
