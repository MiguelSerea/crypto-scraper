# scheduler/auto_scraper.py
import schedule
import time
import threading
from datetime import datetime
from main import main as run_scraper
import logging

class AutoScraper:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.is_running = False
    
    def setup_schedule(self):
        """Configura agendamento automático"""
        # Executar a cada 1 hora
        schedule.every().hour.do(self.scheduled_scrape)
        
        # Executar todos os dias às 9:00
        schedule.every().day.at("09:00").do(self.scheduled_scrape)
        
        # Executar toda segunda-feira às 8:00
        schedule.every().monday.at("08:00").do(self.scheduled_scrape)
        
        self.logger.info("Agendamento configurado:")
        self.logger.info("- A cada 1 hora")
        self.logger.info("- Diariamente às 9:00")
        self.logger.info("- Segundas-feiras às 8:00")
    
    def scheduled_scrape(self):
        """Executa scraping agendado"""
        self.logger.info(f"Iniciando scraping agendado - {datetime.now()}")
        
        try:
            success = run_scraper()
            if success:
                self.logger.info("✅ Scraping agendado concluído com sucesso")
            else:
                self.logger.error("❌ Scraping agendado falhou")
        except Exception as e:
            self.logger.error(f"❌ Erro no scraping agendado: {e}")
    
    def start_scheduler(self):
        """Inicia o scheduler em thread separada"""
        if self.is_running:
            self.logger.warning("Scheduler já está rodando")
            return
        
        self.is_running = True
        self.setup_schedule()
        
        def run_scheduler():
            while self.is_running:
                schedule.run_pending()
                time.sleep(60)  # Verificar a cada minuto
        
        scheduler_thread = threading.Thread(target=run_scheduler, daemon=True)
        scheduler_thread.start()
        
        self.logger.info("🕒 Scheduler iniciado")
    
    def stop_scheduler(self):
        """Para o scheduler"""
        self.is_running = False
        schedule.clear()
        self.logger.info("🛑 Scheduler parado")

# scheduler_main.py
def main():
    """Executa scraper com agendamento automático"""
    import logging
    from config import LOGS_DIR
    
    # Setup logging
    log_file = LOGS_DIR / "scheduler.log"
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler()
        ]
    )
    
    logger = logging.getLogger(__name__)
    
    # Criar e iniciar scheduler
    auto_scraper = AutoScraper()
    auto_scraper.start_scheduler()
    
    logger.info("🚀 Scraper automático iniciado")
    logger.info("Pressione Ctrl+C para parar")
    
    try:
        # Executar uma vez imediatamente
        logger.info("Executando scraping inicial...")
        run_scraper()
        
        # Manter o programa rodando
        while True:
            time.sleep(10)
            
    except KeyboardInterrupt:
        logger.info("Parando scheduler...")
        auto_scraper.stop_scheduler()
        logger.info("✅ Scheduler parado com sucesso")

if __name__ == "__main__":
    main()