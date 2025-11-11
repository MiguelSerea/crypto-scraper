# debug_volume.py
import requests
from bs4 import BeautifulSoup
from fake_useragent import UserAgent
import re

def debug_volume_extraction():
    """Debug específico para extração de volume"""
    
    ua = UserAgent()
    session = requests.Session()
    session.headers.update({
        'User-Agent': ua.random,
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'pt-BR,pt;q=0.9,en;q=0.8',
    })
    
    url = "https://coinmarketcap.com/pt-br/"
    response = session.get(url)
    soup = BeautifulSoup(response.content, 'html.parser')
    
    # Encontrar tabela
    table = soup.find('table', class_='cmc-table')
    tbody = table.find('tbody')
    rows = tbody.find_all('tr')
    
    print("🔍 DEBUG ESPECÍFICO DE VOLUME\n")
    
    # Analisar primeiras 3 linhas
    for i, row in enumerate(rows[:3], 1):
        cells = row.find_all('td')
        if len(cells) >= 9:
            volume_cell = cells[8]
            
            print(f"=== LINHA {i} ===")
            print(f"Texto completo da célula: '{volume_cell.get_text(strip=True)}'")
            
            # Procurar links
            links = volume_cell.find_all('a')
            print(f"Links encontrados: {len(links)}")
            for j, link in enumerate(links):
                href = link.get('href', '')
                text = link.get_text(strip=True)
                print(f"  Link {j+1}: href='{href}' text='{text}'")
            
            # Procurar elementos com classes específicas
            elements = volume_cell.find_all(['p', 'span'])
            print(f"Elementos p/span: {len(elements)}")
            for j, elem in enumerate(elements):
                classes = ' '.join(elem.get('class', []))
                text = elem.get_text(strip=True)
                print(f"  Elem {j+1}: classes='{classes}' text='{text}'")
            
            # Testar regex
            full_text = volume_cell.get_text(strip=True)
            patterns = [
                r'R\$([0-9.,]+(?:[0-9]{3,}))',
                r'([0-9.,]+[KMBT])',
                r'R\$([0-9.,]+)',
            ]
            
            print("Regex matches:")
            for pattern in patterns:
                matches = re.findall(pattern, full_text)
                print(f"  Pattern '{pattern}': {matches}")
            
            print("-" * 50)

if __name__ == "__main__":
    debug_volume_extraction()