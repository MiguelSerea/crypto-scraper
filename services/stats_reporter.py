# services/stats_reporter.py
import pandas as pd
from typing import List, Dict
import logging
from datetime import datetime

class StatsReporter:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
    
    def generate_market_stats(self, crypto_data: List[Dict]) -> Dict:
        """Gera estatísticas do mercado"""
        if not crypto_data:
            return {}
        
        df = pd.DataFrame(crypto_data)
        
        stats = {
            'total_cryptos': len(df),
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'price_stats': self._calculate_price_stats(df),
            'market_cap_stats': self._calculate_market_cap_stats(df),
            'change_stats': self._calculate_change_stats(df),
            'top_performers': self._get_top_performers(df),
            'market_sentiment': self._calculate_market_sentiment(df)
        }
        
        return stats
    
    def _calculate_price_stats(self, df: pd.DataFrame) -> Dict:
        """Estatísticas de preço"""
        price_col = 'price_brl'
        if price_col not in df.columns:
            return {}
        
        prices = df[price_col].dropna()
        
        return {
            'avg_price': float(prices.mean()),
            'median_price': float(prices.median()),
            'min_price': float(prices.min()),
            'max_price': float(prices.max()),
            'std_price': float(prices.std())
        }
    
    def _calculate_market_cap_stats(self, df: pd.DataFrame) -> Dict:
        """Estatísticas de market cap"""
        mcap_col = 'market_cap_brl'
        if mcap_col not in df.columns:
            return {}
        
        market_caps = df[mcap_col].dropna()
        total_market_cap = market_caps.sum()
        
        return {
            'total_market_cap': float(total_market_cap),
            'avg_market_cap': float(market_caps.mean()),
            'btc_dominance': float(market_caps.iloc[0] / total_market_cap * 100) if len(market_caps) > 0 else 0,
            'top_10_dominance': float(market_caps.head(10).sum() / total_market_cap * 100) if len(market_caps) >= 10 else 0
        }
    
    def _calculate_change_stats(self, df: pd.DataFrame) -> Dict:
        """Estatísticas de variação"""
        changes = {}
        
        for period in ['1h', '24h', '7d']:
            col = f'change_{period}'
            if col in df.columns:
                change_data = df[col].dropna()
                changes[period] = {
                    'avg_change': float(change_data.mean()),
                    'positive_count': int((change_data > 0).sum()),
                    'negative_count': int((change_data < 0).sum()),
                    'neutral_count': int((change_data == 0).sum())
                }
        
        return changes
    
    def _get_top_performers(self, df: pd.DataFrame) -> Dict:
        """Top performers por período"""
        performers = {}
        
        for period in ['1h', '24h', '7d']:
            col = f'change_{period}'
            if col in df.columns and 'name' in df.columns:
                # Top gainers
                top_gainers = df.nlargest(5, col)[['name', 'symbol', col]].to_dict('records')
                # Top losers
                top_losers = df.nsmallest(5, col)[['name', 'symbol', col]].to_dict('records')
                
                performers[period] = {
                    'gainers': top_gainers,
                    'losers': top_losers
                }
        
        return performers
    
    def _calculate_market_sentiment(self, df: pd.DataFrame) -> Dict:
        """Calcula sentimento do mercado"""
        if 'change_24h' not in df.columns:
            return {}
        
        changes_24h = df['change_24h'].dropna()
        
        positive = (changes_24h > 0).sum()
        negative = (changes_24h < 0).sum()
        neutral = (changes_24h == 0).sum()
        total = len(changes_24h)
        
        if total == 0:
            return {}
        
        sentiment_score = (positive - negative) / total
        
        if sentiment_score > 0.2:
            sentiment = "Muito Positivo"
        elif sentiment_score > 0.05:
            sentiment = "Positivo"
        elif sentiment_score > -0.05:
            sentiment = "Neutro"
        elif sentiment_score > -0.2:
            sentiment = "Negativo"
        else:
            sentiment = "Muito Negativo"
        
        return {
            'sentiment': sentiment,
            'sentiment_score': float(sentiment_score),
            'positive_percentage': float(positive / total * 100),
            'negative_percentage': float(negative / total * 100),
            'neutral_percentage': float(neutral / total * 100)
        }
    
    def print_stats_summary(self, stats: Dict):
        """Imprime resumo das estatísticas"""
        print("\n" + "="*60)
        print("📈 ESTATÍSTICAS DO MERCADO")
        print("="*60)
        
        if 'total_cryptos' in stats:
            print(f"Total de Criptomoedas: {stats['total_cryptos']}")
        
        if 'market_cap_stats' in stats:
            mcap = stats['market_cap_stats']
            if 'total_market_cap' in mcap:
                print(f"Market Cap Total: R\$ {mcap['total_market_cap']:,.0f}")
            if 'btc_dominance' in mcap:
                print(f"Dominância Bitcoin: {mcap['btc_dominance']:.1f}%")
        
        if 'market_sentiment' in stats:
            sentiment = stats['market_sentiment']
            if 'sentiment' in sentiment:
                print(f"Sentimento do Mercado: {sentiment['sentiment']}")
                print(f"Cryptos em Alta: {sentiment.get('positive_percentage', 0):.1f}%")
                print(f"Cryptos em Baixa: {sentiment.get('negative_percentage', 0):.1f}%")
        
        print("="*60)