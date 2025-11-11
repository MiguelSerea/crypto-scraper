# utils/data_validator.py
import re
from typing import Dict, List
import logging

class DataValidator:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
    
    def validate_crypto_data(self, crypto: Dict) -> Dict:
        """Valida e limpa dados de uma criptomoeda"""
        validated = {}
        
        # Validar campos
        validated['rank'] = self._validate_rank(crypto.get('rank'))
        validated['name'] = self._validate_name(crypto.get('name'))
        validated['symbol'] = self._validate_symbol(crypto.get('symbol'))
        validated['price_brl'] = self._validate_price(crypto.get('price_brl'))
        validated['change_1h'] = self._validate_percentage(crypto.get('change_1h'))
        validated['change_24h'] = self._validate_percentage(crypto.get('change_24h'))
        validated['change_7d'] = self._validate_percentage(crypto.get('change_7d'))
        validated['market_cap_brl'] = self._validate_monetary_value(crypto.get('market_cap_brl'))
        validated['volume_24h_brl'] = self._validate_monetary_value(crypto.get('volume_24h_brl'))
        validated['circulating_supply'] = self._validate_supply(crypto.get('circulating_supply'))
        validated['scraped_at'] = crypto.get('scraped_at', '')
        
        return validated
    
    def _validate_rank(self, rank) -> int:
        """Valida ranking"""
        if isinstance(rank, int) and 1 <= rank <= 10000:
            return rank
        try:
            rank_int = int(rank)
            return max(1, min(rank_int, 10000))
        except (ValueError, TypeError):
            return 0
    
    def _validate_name(self, name) -> str:
        """Valida nome"""
        if not name or not isinstance(name, str):
            return "Unknown"
        clean_name = re.sub(r'[^\w\s-]', '', name.strip())
        return clean_name[:50] if clean_name else "Unknown"
    
    def _validate_symbol(self, symbol) -> str:
        """Valida símbolo"""
        if not symbol or not isinstance(symbol, str):
            return "UNK"
        clean_symbol = re.sub(r'[^\w]', '', symbol.upper().strip())
        return clean_symbol[:10] if clean_symbol else "UNK"
    
    def _validate_price(self, price) -> float:
        """Valida preço"""
        try:
            price_float = float(price) if price is not None else 0.0
            return max(0.0, price_float) if price_float < 1e12 else 0.0
        except (ValueError, TypeError):
            return 0.0
    
    def _validate_percentage(self, percentage) -> float:
        """Valida percentual"""
        try:
            pct_float = float(percentage) if percentage is not None else 0.0
            return max(-1000.0, min(pct_float, 1000.0))
        except (ValueError, TypeError):
            return 0.0
    
    def _validate_monetary_value(self, value) -> float:
        """Valida valores monetários"""
        try:
            value_float = float(value) if value is not None else 0.0
            return max(0.0, value_float) if value_float < 1e18 else 0.0
        except (ValueError, TypeError):
            return 0.0
    
    def _validate_supply(self, supply) -> str:
        """Valida fornecimento"""
        if not supply or not isinstance(supply, str):
            return ""
        clean_supply = re.sub(r'[<>"\'&]', '', supply.strip())
        return clean_supply[:30]
    
    def validate_batch(self, crypto_list: List[Dict]) -> List[Dict]:
        """Valida lista de criptomoedas"""
        validated_list = []
        
        for i, crypto in enumerate(crypto_list):
            try:
                validated = self.validate_crypto_data(crypto)
                validated_list.append(validated)
            except Exception as e:
                self.logger.warning(f"Erro ao validar crypto {i}: {e}")
                continue
        
        self.logger.info(f"Validados {len(validated_list)} de {len(crypto_list)} registros")
        return validated_list