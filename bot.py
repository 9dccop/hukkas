"""Hukkas — AI Airdrop Hunter Bot (Main)"""
import os
import logging
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
logger = logging.getLogger("hukkas")


def main():
    logger.info("🚀 Hukkas starting up...")
    
    # Initialize modules
    from airdrop.analyzer import AirdropAnalyzer
    from airdrop.tracker import ProgressTracker
    from wallet.manager import WalletManager
    
    analyzer = AirdropAnalyzer()
    tracker = ProgressTracker()
    wallet_mgr = WalletManager()
    
    logger.info("✅ All modules loaded")
    logger.info("📊 Checking active airdrops...")
    
    # Example: scan for new airdrops
    # airdrops = analyzer.scan()
    # for drop in airdrops:
    #     logger.info(f"Found: {drop.name} — {drop.value}")
    
    logger.info("🤖 Hukkas is ready. Listening for commands...")


if __name__ == "__main__":
    main()
