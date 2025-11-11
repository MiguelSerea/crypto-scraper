# test_clean.py
from scrapers.selenium_scraper import SeleniumCryptoScraper
import logging

def test_clean():
    """Teste limpo sem warnings"""
    
    logging.basicConfig(level=logging.INFO)
    
    print("🚀 TESTE LIMPO DO SCRAPER")
    print("=" * 50)
    
    scraper = SeleniumCryptoScraper()
    cryptos = scraper.scrape_top_cryptos(limit=10)
    
    print(f"\n✅ {len(cryptos)} criptomoedas extraídas!")
    
    total_volume = sum(c['volume_24h_brl'] for c in cryptos)
    print(f"Volume total: R\$ {total_volume:,.0f}")
    
    for i, crypto in enumerate(cryptos[:5], 1):
        print(f"{i}. {crypto['name']} - R\$ {crypto['price_brl']:,.2f} - Volume: R\$ {crypto['volume_24h_brl']:,.0f}")
    
    return len(cryptos) > 0

if __name__ == "__main__":
    success = test_clean()
    print(f"\n�� Resultado: {'✅ SUCESSO!' if success else '❌ FALHOU'}")