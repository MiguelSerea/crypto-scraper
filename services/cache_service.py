# services/cache_service.py
import json
import time
from typing import Dict, List, Optional
import redis
from datetime import datetime, timedelta

class CacheService:
    def __init__(self, redis_url: str = "redis://localhost:6379"):
        self.redis_client = redis.from_url(redis_url)
        self.default_ttl = 300  # 5 minutos
    
    def get_cached_data(self, key: str) -> Optional[Dict]:
        """
        Obtém dados do cache
        """
        try:
            cached = self.redis_client.get(key)
            if cached:
                return json.loads(cached)
        except Exception as e:
            print(f"Erro ao ler cache: {e}")
        
        return None
    
    def set_cached_data(self, key: str, data: Dict, ttl: int = None) -> bool:
        """
        Salva dados no cache
        """
        try:
            ttl = ttl or self.default_ttl
            serialized = json.dumps(data, default=str)
            self.redis_client.setex(key, ttl, serialized)
            return True
        except Exception as e:
            print(f"Erro ao salvar cache: {e}")
            return False
    
    def is_rate_limited(self, identifier: str, max_requests: int = 60, window: int = 3600) -> bool:
        """
        Verifica rate limiting
        """
        try:
            key = f"rate_limit:{identifier}"
            current = self.redis_client.get(key)
            
            if current is None:
                self.redis_client.setex(key, window, 1)
                return False
            
            if int(current) >= max_requests:
                return True
            
            self.redis_client.incr(key)
            return False
            
        except Exception:
            return False  # Em caso de erro, permitir request

# services/smart_aggregator.py
class SmartCryptoAggregator:
    def __init__(self):
        self.cache = CacheService()
        self.cmc_client = CoinMarketCapClient()
        self.coincap_client = CoinCapClient()
        self.cryptocompare_client = CryptoCompareClient()
        
        # Ordem de prioridade das fontes
        self.sources = [
            ('coinmarketcap', self.cmc_client),
            ('coincap', self.coincap_client),
            ('cryptocompare', self.cryptocompare_client)
        ]
    
    def get_top_cryptos(self, limit: int = 100, force_refresh: bool = False) -> List[Dict]:
        """
        Obtém top cryptos com cache inteligente e fallback
        """
        cache_key = f"top_cryptos:{limit}"
        
        # Verificar cache primeiro
        if not force_refresh:
            cached_data = self.cache.get_cached_data(cache_key)
            if cached_data:
                print("Dados obtidos do cache")
                return cached_data['data']
        
        # Tentar cada fonte em ordem de prioridade
        for source_name, client in self.sources:
            # Verificar rate limiting
            if self.cache.is_rate_limited(f"source:{source_name}"):
                print(f"Rate limit atingido para {source_name}")
                continue
            
            try:
                print(f"Tentando obter dados de {source_name}")
                data = client.get_top_cryptos(limit)
                
                if data and len(data) > 0:
                    # Salvar no cache
                    cache_data = {
                        'data': data,
                        'source': source_name,
                        'timestamp': int(time.time())
                    }
                    self.cache.set_cached_data(cache_key, cache_data)
                    
                    print(f"Dados obtidos com sucesso de {source_name}")
                    return data
                
            except Exception as e:
                print(f"Erro em {source_name}: {e}")
                continue
        
        # Se todas as fontes falharam, tentar cache expirado
        expired_cache = self.cache.get_cached_data(f"{cache_key}:backup")
        if expired_cache:
            print("Usando dados de backup do cache")
            return expired_cache['data']
        
        raise Exception("Não foi possível obter dados de nenhuma fonte")