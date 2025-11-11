# scrapers/selenium_scraper.py - VERSÃO CORRIGIDA COMPLETA
import time
import random
import logging
from typing import List, Dict, Optional
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import re

class SeleniumCryptoScraper:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.driver = None
        
    def _setup_driver(self):
        """Configurar driver do Chrome - VERSÃO MAIS ROBUSTA"""
        chrome_options = Options()
        
  
        chrome_options.add_argument('--headless')
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-gpu')
        chrome_options.add_argument('--window-size=1920,1080')
        
       
        chrome_options.add_argument('--disable-blink-features=AutomationControlled')
        chrome_options.add_argument('--disable-extensions')
        chrome_options.add_argument('--disable-plugins')
        chrome_options.add_argument('--disable-images') 
        chrome_options.add_argument('--disable-javascript') 
        chrome_options.add_argument('--disable-web-security')
        chrome_options.add_argument('--allow-running-insecure-content')
        chrome_options.add_argument('--ignore-certificate-errors')
        chrome_options.add_argument('--ignore-ssl-errors')
        chrome_options.add_argument('--ignore-certificate-errors-spki-list')
        
 
        chrome_options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')
        
     
        chrome_options.add_argument('--max_old_space_size=4096')
        chrome_options.add_argument('--memory-pressure-off')
        
        try:
            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
            
          
            self.driver.set_page_load_timeout(30)
            self.driver.implicitly_wait(10)
            
            self.logger.info("✅ ChromeDriver configurado com sucesso")
            
        except Exception as e:
            self.logger.error(f"❌ Erro ao configurar ChromeDriver: {e}")
            raise

    def scrape_top_cryptos(self, limit: int = 500) -> List[Dict]:
        """Scraping SIMPLIFICADO - sem scroll complexo"""
        try:
            self._setup_driver()
            
            all_cryptos = []
            pages_needed = min(5, (limit // 100) + 1)  
            
            self.logger.info(f"Coletando cryptos em {pages_needed} páginas...")
            
            for page_num in range(1, pages_needed + 1):
                try:
             
                    if page_num == 1:
                        url = "https://coinmarketcap.com/pt-br/?lang=pt-br"
                    else:
                        url = f"https://coinmarketcap.com/pt-br/?lang=pt-br&page={page_num}"
                    
                    self.logger.info(f"📄 Página {page_num}/{pages_needed}: {url}")
                    
                    self.driver.get(url)
                    
                    time.sleep(5)  
                    
                    self._aggressive_scroll()
                    
                    page_source = self.driver.page_source
                    page_cryptos = self._parse_crypto_table(page_source)
                    
                    if page_cryptos:
                        all_cryptos.extend(page_cryptos)
                        self.logger.info(f"✅ Página {page_num}: {len(page_cryptos)} cryptos (Total: {len(all_cryptos)})")
                    else:
                        self.logger.warning(f"⚠️ Página {page_num}: Nenhuma crypto encontrada")
                    
               
                    time.sleep(3)
                    
                except Exception as e:
                    self.logger.error(f"❌ Erro na página {page_num}: {e}")
                    continue  
            
            self.logger.info(f"🎯 Total coletado: {len(all_cryptos)} cryptos")
            return all_cryptos[:limit]
            
        except Exception as e:
            self.logger.error(f"❌ Erro geral no scraping: {e}")
            return []
        finally:
            if self.driver:
                try:
                    self.driver.quit()
                except:
                    pass

    def _simple_scroll(self):
        """Scroll simples sem complexidade"""
        try:
        
            for i in range(5):
                self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                time.sleep(2)
            
            self.logger.debug("✅ Scroll simples concluído")
            
        except Exception as e:
            self.logger.warning(f"⚠️ Erro no scroll: {e}")
            
    def _aggressive_scroll(self):
        """Scroll mais agressivo para forçar mais carregamento"""
        try:
            self.logger.info("🔄 Iniciando scroll agressivo...")
            
          
            for round in range(3):
                for i in range(8):
                    self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                    time.sleep(1.5)
                
   
                for i in range(10):
                    scroll_position = i * 500
                    self.driver.execute_script(f"window.scrollTo(0, {scroll_position});")
                    time.sleep(0.8)
                
                self.driver.execute_script("""
                    let table = document.querySelector('table.cmc-table tbody');
                    if (table) {
                        let rows = table.querySelectorAll('tr');
                        for(let i = 0; i < rows.length; i += 10) {
                            if(rows[i]) rows[i].scrollIntoView({behavior: 'smooth'});
                        }
                    }
                """)
                time.sleep(2)
            
            self.logger.info("✅ Scroll agressivo concluído")
            
        except Exception as e:
            self.logger.warning(f"⚠️ Erro no scroll agressivo: {e}")

    def _scroll_to_load_page_content(self) -> int:
        """Scroll dentro da página atual para carregar lazy loading"""
        
        initial_count = self._count_visible_cryptos()
        self.logger.info(f"Cryptos inicialmente visíveis: {initial_count}")
        
        max_attempts = 15
        stagnant_attempts = 0
        last_count = initial_count
        
        for attempt in range(max_attempts):
            self.driver.execute_script("""
                // Encontrar a tabela
                let table = document.querySelector('table.cmc-table');
                if (table) {
                    // Scroll até o final da tabela
                    table.scrollIntoView({behavior: 'smooth', block: 'end'});
                }
            """)
            time.sleep(2)
            
         
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(2)
     
            self.driver.execute_script("window.scrollBy(0, -500);")
            time.sleep(1)
            self.driver.execute_script("window.scrollBy(0, 1000);")
            time.sleep(2)
            
       
            current_count = self._count_visible_cryptos()
            
            self.logger.debug(f"Tentativa {attempt + 1}: {current_count} cryptos visíveis")
            
   
            if current_count >= 80:
                self.logger.info(f"✅ Carregamento completo: {current_count} cryptos visíveis")
                break
   
            if current_count == last_count:
                stagnant_attempts += 1
                if stagnant_attempts >= 3:
                    self.logger.info(f"⚠️ Carregamento estagnado: {current_count} cryptos visíveis")
                    break
            else:
                stagnant_attempts = 0
            
            last_count = current_count
        
        final_count = self._count_visible_cryptos()
        self.logger.info(f"🎯 Carregamento da página finalizado: {final_count} cryptos visíveis")
        
        return final_count

    def _count_visible_cryptos(self) -> int:
        """Contar quantas cryptos estão realmente visíveis/carregadas"""
        try:
            rows = self.driver.find_elements(By.CSS_SELECTOR, "table.cmc-table tbody tr")
            
            visible_count = 0
            for row in rows:
                try:
                    price_cell = row.find_elements(By.TAG_NAME, "td")[3] if len(row.find_elements(By.TAG_NAME, "td")) > 3 else None
                    
                    if price_cell and price_cell.text.strip():
                        if any(char.isdigit() for char in price_cell.text):
                            visible_count += 1
                            
                except Exception:
                    continue
            
            return visible_count
            
        except Exception as e:
            self.logger.warning(f"Erro ao contar cryptos visíveis: {e}")
            return 0

    def _parse_crypto_table(self, html_content: str) -> List[Dict]:
        """Parse da tabela de criptomoedas - VERSÃO CORRIGIDA"""
        soup = BeautifulSoup(html_content, 'html.parser')
        
        table = soup.find('table', class_='cmc-table')
        if not table:
            self.logger.error("Tabela não encontrada")
            return []
        
        tbody = table.find('tbody')
        if not tbody:
            self.logger.error("Tbody não encontrado")
            return []
        
        rows = tbody.find_all('tr')
        self.logger.info(f"Encontradas {len(rows)} linhas na tabela")
        
        cryptos = []
        valid_count = 0
        
        for i, row in enumerate(rows, 1):
            try:
                crypto_data = self._parse_crypto_row(row, i)
                if crypto_data:
                    cryptos.append(crypto_data)
                    valid_count += 1
                    
                    if valid_count <= 10 or valid_count % 50 == 0:
                        self.logger.debug(f"Crypto {valid_count}: {crypto_data['name']} - R\$ {crypto_data['price_brl']:,.2f}")
            except Exception as e:
                self.logger.warning(f"Erro na linha {i}: {e}")
                continue
        
        self.logger.info(f"Extraídas {len(cryptos)} criptomoedas válidas de {len(rows)} linhas")
        return cryptos
    
    def _parse_crypto_row(self, row, rank_fallback: int) -> Optional[Dict]:
        """Parse de uma linha da tabela - VERSÃO MELHORADA"""
        cells = row.find_all('td')
        
        if len(cells) < 8:
            return None
        
        try:
       
            rank = self._extract_rank(cells[1]) or rank_fallback
            
          
            name_data = self._parse_name_cell_improved(cells[2])
            if not name_data['name'] or len(name_data['name']) < 2:
                return None
            
       
            price = self._parse_price_improved(cells[3])
            if price <= 0.0:
                return None
            
       
            change_1h = self._parse_percentage(cells[4]) if len(cells) > 4 else 0.0
            change_24h = self._parse_percentage(cells[5]) if len(cells) > 5 else 0.0
            change_7d = self._parse_percentage(cells[6]) if len(cells) > 6 else 0.0
            
         
            market_cap = self._parse_market_cap_cell(cells[7]) if len(cells) > 7 else 0.0
            volume = self._parse_volume_cell(cells[8]) if len(cells) > 8 else 0.0
            supply = self._parse_supply_cell(cells[9]) if len(cells) > 9 else "N/A"
            
            return {
                'rank': rank,
                'name': name_data['name'],
                'symbol': name_data['symbol'],
                'price_brl': price,
                'change_1h': change_1h,
                'change_24h': change_24h,
                'change_7d': change_7d,
                'market_cap_brl': market_cap,
                'volume_24h_brl': volume,
                'circulating_supply': supply,
                'scraped_at': time.strftime('%Y-%m-%d %H:%M:%S')
            }
            
        except Exception as e:
            self.logger.warning(f"Erro ao processar linha {rank_fallback}: {e}")
            return None
    
    def _extract_rank(self, cell) -> Optional[int]:
        """Extrai ranking"""
        text = self._get_text(cell)
        numbers = re.findall(r'\d+', text)
        return int(numbers[0]) if numbers else None
    
    def _parse_name_cell_improved(self, cell) -> Dict[str, str]:
        """Extrai nome e símbolo - VERSÃO MELHORADA"""
        text = self._get_text(cell)
        
        name_elem = cell.find('p', class_='coin-item-name')
        symbol_elem = cell.find('p', class_='coin-item-symbol')
        
        if name_elem and symbol_elem:
            name = self._get_text(name_elem)
            symbol = self._get_text(symbol_elem)
            if name and symbol:
                return {'name': name, 'symbol': symbol}

        links = cell.find_all('a')
        for link in links:
            link_text = self._get_text(link)
            if len(link_text) > 2:
                result = self._extract_name_symbol_from_text(link_text)
                if result['name'] and result['symbol']:
                    return result
        
        for elem in cell.find_all(['span', 'div', 'p']):
            elem_text = self._get_text(elem)
            if len(elem_text) > 2:
                result = self._extract_name_symbol_from_text(elem_text)
                if result['name'] and result['symbol']:
                    return result
        
        if text:
            result = self._extract_name_symbol_from_text(text)
            if result['name']:
                return result
        
        return {'name': 'Unknown', 'symbol': 'UNK'}
    
    def _extract_name_symbol_from_text(self, text: str) -> Dict[str, str]:
        """Extrai nome e símbolo de um texto"""
        text = text.strip()
        
        match = re.match(r'^(.+?)\s+([A-Z]{2,10})$', text)
        if match:
            name = match.group(1).strip()
            symbol = match.group(2).strip()
            return {'name': name, 'symbol': symbol}
        
        match = re.match(r'^(.+?)([A-Z]{2,10})$', text)
        if match:
            name = match.group(1).strip()
            symbol = match.group(2).strip()
            if len(name) >= 3 and len(symbol) <= 10:
                return {'name': name, 'symbol': symbol}
        
        if len(text) >= 2:
            symbol = ''.join([c.upper() for c in text if c.isalpha()])[:6]
            return {'name': text, 'symbol': symbol}
        
        return {'name': '', 'symbol': ''}
    
    def _parse_price_improved(self, cell) -> float:
        """Extrai preço - VERSÃO MELHORADA"""
        text = self._get_text(cell)
        
       
        price_patterns = [
            r'R\$?\s*([0-9.,]+)',  
            r'([0-9]{1,3}(?:[.,][0-9]{3})*(?:[.,][0-9]{2})?)',  
            r'([0-9]+[.,][0-9]+)',  
            r'([0-9]+)'  
        ]
        
        for pattern in price_patterns:
            match = re.search(pattern, text)
            if match:
                price_str = match.group(1)
                
              
                if ',' in price_str and '.' in price_str:
                    
                    price_str = price_str.replace('.', '').replace(',', '.')
                elif ',' in price_str:
                    parts = price_str.split(',')
                    if len(parts) == 2 and len(parts[1]) <= 2:
                        price_str = price_str.replace(',', '.')
                    else:
                        price_str = price_str.replace(',', '')
                
                try:
                    price = float(price_str)
                    if price > 0:
                        return price
                except ValueError:
                    continue
        
        return 0.0
    
    def _parse_percentage(self, cell) -> float:
        """Extrai variação percentual"""
        text = self._get_text(cell)
        
        cell_html = str(cell)
        is_negative = any(indicator in cell_html for indicator in [
            'dJLZma', 'icon-Caret-down', 'negative', 'red', 'fall'
        ])
        
        percentage_match = re.search(r'([0-9,]+(?:\.[0-9]+)?)%?', text)
        if percentage_match:
            percentage_str = percentage_match.group(1).replace(',', '.')
            try:
                percentage = float(percentage_str)
                return -percentage if is_negative else percentage
            except ValueError:
                pass
        
        return 0.0
    
    
                                 
    def _parse_market_cap_cell(self, cell) -> float:
        """Extrai market cap"""
        text = self._get_text(cell)
        parts = text.split('R\$')
        if len(parts) >= 3:
            full_value = parts[-1]
            return self._parse_currency_value(full_value)
        
        abbrev_match = re.search(r'R\$([0-9.,]+[KMBT])', text)
        if abbrev_match:
            return self._parse_abbreviated_value(abbrev_match.group(1))
        
        return 0.0
    
    def _parse_volume_cell(self, cell) -> float:
        """Extrai volume"""
        
        links = cell.find_all('a')
        for link in links:
            href = link.get('href', '')
            if 'markets' in href:
                link_text = self._get_text(link)
                if link_text.startswith('R\$'):
                    volume = self._parse_currency_value(link_text)
                    if volume > 0:
                        return volume
        
        font_elem = cell.find('p', class_=lambda x: x and 'font_weight_500' in x)
        if font_elem:
            elem_text = self._get_text(font_elem)
            if elem_text.startswith('R\$'):
                volume = self._parse_currency_value(elem_text)
                if volume > 0:
                    return volume
        
        return 0.0
    
    def _parse_supply_cell(self, cell) -> str:
        """Extrai supply"""
        text = self._get_text(cell)
        return text.strip()
    
    def _parse_currency_value(self, text: str) -> float:
        """Converte texto de moeda para float"""
        if not text:
            return 0.0

        clean_text = re.sub(r'[R\$\s]', '', text)
        
        multiplier = 1
        for suffix in ['T', 'B', 'M', 'K']:
            if suffix in clean_text.upper():
                multipliers = {'K': 1_000, 'M': 1_000_000, 'B': 1_000_000_000, 'T': 1_000_000_000_000}
                multiplier = multipliers[suffix]
                clean_text = clean_text.upper().replace(suffix, '')
                break
        
        if ',' in clean_text:
            parts = clean_text.split(',')
            
            if len(parts[-1]) <= 3 and len(parts) == 2:
                integer_part = parts[0].replace('.', '')
                decimal_part = parts[1]
                clean_text = f"{integer_part}.{decimal_part}"
            else:
                clean_text = clean_text.replace(',', '')
        else:
            if clean_text.count('.') > 1:
                clean_text = clean_text.replace('.', '')
        
        try:
            value = float(clean_text) * multiplier
            return value
        except (ValueError, TypeError):
            return 0.0
    
    def _parse_abbreviated_value(self, text: str) -> float:
        """Converte valores abreviados"""
        if not text:
            return 0.0
        
        match = re.search(r'([0-9.,]+)\s*([KMBT])', text.upper())
        if not match:
            return 0.0
        
        number_str = match.group(1).replace(',', '.')
        multiplier_str = match.group(2)
        
        try:
            number = float(number_str)
            multipliers = {
                'K': 1_000, 
                'M': 1_000_000, 
                'B': 1_000_000_000, 
                'T': 1_000_000_000_000
            }
            multiplier = multipliers.get(multiplier_str, 1)
            return number * multiplier
        except (ValueError, TypeError):
            return 0.0
    
    def _get_text(self, element) -> str:
        """Extrai texto limpo"""
        if element is None:
            return ""
        return element.get_text(strip=True) if hasattr(element, 'get_text') else str(element).strip()