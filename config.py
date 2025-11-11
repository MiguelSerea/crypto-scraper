# config.py
import os
from pathlib import Path
from datetime import datetime

# Diretórios
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
LOGS_DIR = BASE_DIR / "logs"

# Criar diretórios se não existirem
DATA_DIR.mkdir(exist_ok=True)
LOGS_DIR.mkdir(exist_ok=True)

# Configurações do scraper
SCRAPER_CONFIG = {
    "delay_min": 2,
    "delay_max": 5,
    "max_retries": 3,
    "timeout": 30,
    "user_agents": [
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    ]
}

# Configurações Excel
EXCEL_CONFIG = {
    "sheet_name": "Cryptocurrencies",
    "auto_filter": True,
    "freeze_panes": True
}

# URLs
COINMARKETCAP_BASE_URL = "https://coinmarketcap.com"

def get_output_filename():
    """Gera nome do arquivo com timestamp"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return DATA_DIR / f"cryptocurrencies_{timestamp}.xlsx"