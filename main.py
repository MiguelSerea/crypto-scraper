# main.py - Versão com Selenium
import logging
import sys
from pathlib import Path
from scrapers.selenium_scraper import SeleniumCryptoScraper  
from utils.excel_exporter import ExcelExporter
from utils.data_validator import DataValidator
from config import get_output_filename, LOGS_DIR

def setup_logging():
    """Configura sistema de logs"""
    log_file = LOGS_DIR / "scraper.log"
    
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file, encoding='utf-8'),
            logging.StreamHandler(sys.stdout)
        ]
    )

def main():
    """Função principal"""
    # Configurar logging
    setup_logging()
    logger = logging.getLogger(__name__)
    
    print("🚀 CRYPTO SCRAPER COM SELENIUM - 500 CRIPTOMOEDAS")
    print("="*60)
    
    try:
        # Inicializar serviços
        scraper = SeleniumCryptoScraper()  # ✅ Usando Selenium
        excel_exporter = ExcelExporter()
        data_validator = DataValidator()
        
        # Coletar dados
        print("🔍 Coletando dados de 500 criptomoedas com Selenium...")
        print("⏱️ Isso pode levar alguns minutos (fazendo scroll automático)...")
        
        raw_crypto_data = scraper.scrape_top_cryptos(limit=500)
        
        if not raw_crypto_data:
            print("❌ Nenhum dado foi coletado!")
            return False
        
        print(f"✅ Coletados dados de {len(raw_crypto_data)} criptomoedas")
        
        # Validar dados
        print("🧹 Validando dados...")
        crypto_data = data_validator.validate_batch(raw_crypto_data)
        
        if not crypto_data:
            print("❌ Nenhum dado válido!")
            return False
        
        print(f"✅ {len(crypto_data)} registros validados")
        
        # Estatísticas rápidas
        cryptos_with_volume = len([c for c in crypto_data if c['volume_24h_brl'] > 0])
        print(f"📊 Cryptos com volume: {cryptos_with_volume}/{len(crypto_data)} ({cryptos_with_volume/len(crypto_data)*100:.1f}%)")
        
        # Gerar arquivo
        output_file = get_output_filename()
        
        # Exportar para Excel
        print("📁 Exportando para Excel...")
        success = excel_exporter.export_to_excel(crypto_data, output_file)
        
        if success:
            print("✅ Scraping concluído com sucesso!")
            
            # Mostrar estatísticas
            total_cryptos = len(crypto_data)
            positive_24h = len([c for c in crypto_data if c.get('change_24h', 0) > 0])
            negative_24h = len([c for c in crypto_data if c.get('change_24h', 0) < 0])
            
            print(f"\n📈 RESUMO DO MERCADO - {total_cryptos} CRIPTOMOEDAS")
            print("="*60)
            print(f"Total de Criptomoedas: {total_cryptos}")
            print(f"Em Alta (24h): {positive_24h} ({positive_24h/total_cryptos*100:.1f}%)")
            print(f"Em Baixa (24h): {negative_24h} ({negative_24h/total_cryptos*100:.1f}%)")
            
            # Mostrar top 10
            print("\n🏆 TOP 10 CRIPTOMOEDAS:")
            for i, crypto in enumerate(crypto_data[:10], 1):
                change_24h = crypto.get('change_24h', 0)
                direction = "📈" if change_24h > 0 else "📉" if change_24h < 0 else "➡️"
                print(f"{i:2d}. {crypto['name']:<20} ({crypto['symbol']:<6}) - R\$ {crypto['price_brl']:>12,.2f} {direction} {change_24h:+6.2f}%")
            print(f"\n📁 Arquivo salvo: {output_file.name}")
            print(f"📍 Localização: {output_file.absolute()}")
            
            return True
        else:
            print("❌ Erro ao exportar dados")
            return False
            
    except Exception as e:
        logger.error(f"Erro durante execução: {e}")
        print(f"❌ Erro: {e}")
        return False

if __name__ == "__main__":
    success = main()
    
    print("\n" + "="*60)
    if success:
        print("🎉 Execução concluída com sucesso!")
        print("📊 500 criptomoedas capturadas com Selenium!")
    else:
        print("❌ Execução falhou! Verifique os logs.")
    
    input("Pressione Enter para sair...")
    sys.exit(0 if success else 1)