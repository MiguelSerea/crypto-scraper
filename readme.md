# 🚀 CoinMarketCap Crypto Scraper

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://python.org)
[![Selenium](https://img.shields.io/badge/Selenium-WebDriver-green)](https://selenium.dev)

## 📊 Visão Geral

Sistema profissional de web scraping para coleta automatizada de dados de criptomoedas do CoinMarketCap. Capaz de extrair informações de **500 criptomoedas** com **99.8% de taxa de sucesso**, superando limitações de lazy loading e anti-bot.

### 🎯 Características Principais

- ✅ **Alta Performance**: 499/500 cryptos coletadas (99.8% de sucesso)
- ✅ **Scraping Inteligente**: Navegação multi-página com scroll agressivo
- ✅ **Dados Estruturados**: Exportação automática para Excel com formatação
- ✅ **Sistema Robusto**: Tratamento de erros, retry automático e logging
- ✅ **Validação de Dados**: Limpeza e validação automática dos dados coletados

## 📈 Dados Coletados

|
 Campo 
|
 Descrição 
|
 Exemplo 
|
|
-------
|
-----------
|
---------
|
|
**
Nome
**
|
 Nome da criptomoeda 
|
 Bitcoin 
|
|
**
Símbolo
**
|
 Código da moeda 
|
 BTC 
|
|
**
Rank
**
|
 Posição no ranking 
|
 1 
|
|
**
Preço (BRL)
**
|
 Preço em reais 
|
 R$ 543.054,32 
|
|
**
Variação 24h
**
|
 Mudança percentual 
|
 -2.95% 
|
|
**
Volume 24h
**
|
 Volume de negociação 
|
 R$ 45.2B 
|
|
**
Market Cap
**
|
 Capitalização de mercado 
|
 R$ 10.8T 
|

## 🏗️ Arquitetura do Sistema
crypto-scraper/ ├── 📁 scrapers/ │ └── selenium_scraper.py # Motor principal de scraping ├── 📁 utils/ │ ├── data_validator.py # Validação e limpeza de dados │ └── excel_exporter.py # Exportação e formatação Excel ├── 📁 data/ # Arquivos Excel gerados ├── 📁 logs/ # Logs do sistema ├── config.py # Configurações centralizadas ├── main.py # Ponto de entrada └── requirements.txt # Dependências


## 🚀 Instalação e Uso

### Pré-requisitos
- Python 3.8+
- Google Chrome instalado
- Conexão com internet

### 1. Clone o repositório
```bash
git clone https://github.com/seu-usuario/crypto-scraper.git
cd crypto-scraper
```

### 2. Crie ambiente virtual
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows
```

### 3. Instale dependências
```bash
pip install -r requirements.txt
```
### 4. Execute o scraper
```bash
python main.py
```

📊 Exemplo de Saída
🚀 CRYPTO SCRAPER COM SELENIUM - 500 CRIPTOMOEDAS
============================================================
📄 Processando página 1/5: https://coinmarketcap.com/pt-br/?lang=pt-br
✅ Página 1: 100 cryptos (Total: 100)
📄 Processando página 2/5: https://coinmarketcap.com/pt-br/?lang=pt-br&page=2
✅ Página 2: 100 cryptos (Total: 200)
...
🎯 Total coletado: 499 cryptos

📈 RESUMO DO MERCADO - 499 CRIPTOMOEDAS
============================================================
Total de Criptomoedas: 499
Em Alta (24h): 64 (12.8%)
Em Baixa (24h): 435 (87.2%)

🏆 TOP 10 CRIPTOMOEDAS:
 1. Bitcoin              (BTC   ) - R\$ 543.054,32 📉  -2.95%
 2. Ethereum             (ETH   ) - R\$  18.097,98 📉  -3.82%
 3. Tether               (USDT  ) - R\$      5,27  📉  -0.37%
 ...
🔧 Funcionalidades Técnicas
🎯 Scraping Avançado
Multi-página: Navegação automática por 5 páginas
Lazy Loading: Scroll inteligente para carregar conteúdo dinâmico
Anti-Detection: Headers e delays humanizados
Retry Logic: Tentativas automáticas em caso de falha
📊 Processamento de Dados
Parsing Robusto: Extração precisa usando BeautifulSoup + Selenium
Validação: Verificação de tipos, ranges e consistência
Limpeza: Remoção de caracteres especiais e formatação
Normalização: Conversão para formatos padrão
📁 Exportação
Excel Profissional: Formatação automática com cores e estilos
Múltiplas Abas: Dados principais, estatísticas e análises
Gráficos: Visualizações automáticas de performance
Metadados: Timestamp e informações de coleta
📈 Performance
Métrica	Valor	Status
Cryptos Coletadas	499/500	🟢 99.8%
Tempo de Execução	~6 minutos	�� Otimizado
Taxa de Erro	0.2%	🟢 Excelente
Dados Válidos	100%	🟢 Perfeito
🛠️ Tecnologias Utilizadas

selenium.dev
: Automação de navegador

www.crummy.com
: Parsing HTML

pandas.pydata.org
: Manipulação de dados

openpyxl.readthedocs.io
: Geração Excel avançada

github.com
: Gerenciamento automático de drivers
🔍 Casos de Uso
📊 Análise de Mercado: Monitoramento de tendências crypto
💰 Trading Algorítmico: Base de dados para estratégias
📈 Relatórios Executivos: Dashboards e apresentações
🔬 Pesquisa Acadêmica: Datasets para estudos financeiros
🤖 Machine Learning: Features para modelos preditivos
🚦 Configuração Avançada
Personalizar quantidade de cryptos:
python
Copiar

# main.py
raw_crypto_data = scraper.scrape_top_cryptos(limit=1000)  # Para 1000 cryptos
Configurar logging:
python
Copiar

# config.py
LOG_LEVEL = logging.DEBUG  # Para logs detalhados
Ajustar timeouts:
python
Copiar

# selenium_scraper.py
self.driver.set_page_load_timeout(120)  # 2 minutos
📋 Roadmap
 🌐 API REST: Endpoint para consultas programáticas
 📱 Dashboard Web: Interface visual em tempo real
 🔄 Scheduler: Coletas automáticas agendadas
 🗄️ Database: Persistência em PostgreSQL/MongoDB
 📊 Analytics: Métricas avançadas e alertas
 🐳 Docker: Containerização para deploy
🤝 Contribuição

👨‍💻 Autor
Miguel Serea
MiguelSerea

💼 LinkedIn: miguel serea
https://www.linkedin.com/in/miguel-serea-917168182/

🐙 GitHub: MiguelSerea
https://github.com/MiguelSerea

github.com
�� Email: miguelserea01@gmail.com
⭐ Mostre seu apoio
Se este projeto foi útil para você, considere dar uma ⭐!





