# services/coinmarketcap_service.py
import requests
import time
import random
from typing import List, Dict
from scrapers.selenium_scraper import CoinMarketCapParser
from config import SCRAPER_CONFIG, COINMARKETCAP_BASE_URL
import logging

class CoinMarketCapService:
    def __init__(self):
        self.parser = CoinMarketCapParser()
        self.session = requests.Session()
        self.logger = logging.getLogger(__name__)
        
        # Configurar headers
        self.session.headers.update({
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'pt-BR,pt;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate, br',
            'DNT': '1',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        })
    
    def get_top_cryptos(self, limit: int = 100) -> List[Dict]:
        """Obtém as top criptomoedas do CoinMarketCap"""
        try:
            # Usar User-Agent aleatório
            user_agent = random.choice(SCRAPER_CONFIG['user_agents'])
            self.session.headers['User-Agent'] = user_agent
            
            # URL para versão em português
            url = f"{COINMARKETCAP_BASE_URL}/pt-br/"
            
            self.logger.info(f"Fazendo request para: {url}")
            
            # Fazer request
            response = self.session.get(
                url, 
                timeout=SCRAPER_CONFIG['timeout']
            )
            response.raise_for_status()
            
            self.logger.info(f"Response status: {response.status_code}")
            
            # Parse do HTML
            cryptos = self.parser.parse_crypto_table(response.text)
            
            # Aplicar delay
            delay = random.uniform(
                SCRAPER_CONFIG['delay_min'], 
                SCRAPER_CONFIG['delay_max']
            )
            time.sleep(delay)
            
            # Limitar resultados
            return cryptos[:limit]
            
        except requests.RequestException as e:
            self.logger.error(f"Erro ao fazer request: {e}")
            raise
        except Exception as e:
            self.logger.error(f"Erro inesperado: {e}")
            raise