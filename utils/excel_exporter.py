# utils/excel_exporter.py - VERSÃO COMPLETA CORRIGIDA
import pandas as pd
import logging
from pathlib import Path
from typing import List, Dict
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils.dataframe import dataframe_to_rows

class ExcelExporter:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
    
    def export_to_excel(self, crypto_data: List[Dict], output_file: Path) -> bool:
        """Exporta dados para Excel - Versão Completa"""
        try:
            # Criar DataFrame
            df = pd.DataFrame(crypto_data)
            
            # Reordenar colunas
            column_order = [
                'rank', 'name', 'symbol', 'price_brl', 'change_1h', 'change_24h', 
                'change_7d', 'market_cap_brl', 'volume_24h_brl', 'circulating_supply', 'scraped_at'
            ]
            df = df[column_order]
            
            # Renomear colunas para português
            df.columns = [
                'Ranking', 'Nome', 'Símbolo', 'Preço (BRL)', 'Variação 1h (%)', 
                'Variação 24h (%)', 'Variação 7d (%)', 'Market Cap (BRL)', 
                'Volume 24h (BRL)', 'Fornecimento Circulante', 'Data/Hora Coleta'
            ]
            
            with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
                # Aba principal com todos os dados
                df.to_excel(writer, sheet_name='Todas_Cryptos', index=False)
                
                # Aba com Top 100 (se tiver mais de 100)
                if len(df) > 100:
                    df.head(100).to_excel(writer, sheet_name='Top_100', index=False)
                
                # Aba com estatísticas
                self._create_stats_sheet(writer, crypto_data)
                
                # Aba com maiores altas/baixas (se tiver mais de 10)
                if len(crypto_data) > 10:
                    self._create_movers_sheet(writer, crypto_data)
                
                # Formatação
                self._format_workbook(writer, len(crypto_data))
            
            self.logger.info(f"Dados exportados para: {output_file}")
            self.logger.info(f"Total de registros: {len(crypto_data)}")
            return True
            
        except Exception as e:
            self.logger.error(f"Erro ao exportar para Excel: {e}")
            return False

    def _create_stats_sheet(self, writer, crypto_data):
        """Criar aba com estatísticas"""
        stats = {
            'Métrica': [
                'Total de Criptomoedas',
                'Em Alta (24h)',
                'Em Baixa (24h)',
                'Neutras (24h)',
                'Market Cap Total (Top 100)',
                'Volume Total 24h',
                'Preço Médio',
                'Preço Mais Alto',
                'Preço Mais Baixo',
                'Maior Alta 24h',
                'Maior Baixa 24h'
            ],
            'Valor': []
        }
        
        total = len(crypto_data)
        positive = len([c for c in crypto_data if c['change_24h'] > 0])
        negative = len([c for c in crypto_data if c['change_24h'] < 0])
        neutral = total - positive - negative
        
        mcap_total = sum(c['market_cap_brl'] for c in crypto_data[:min(100, total)])
        volume_total = sum(c['volume_24h_brl'] for c in crypto_data)
        avg_price = sum(c['price_brl'] for c in crypto_data) / total if total > 0 else 0
        max_price = max(c['price_brl'] for c in crypto_data) if crypto_data else 0
        min_price = min(c['price_brl'] for c in crypto_data) if crypto_data else 0
        max_gain = max(c['change_24h'] for c in crypto_data) if crypto_data else 0
        max_loss = min(c['change_24h'] for c in crypto_data) if crypto_data else 0
        
        stats['Valor'] = [
            total,
            f"{positive} ({positive/total*100:.1f}%)" if total > 0 else "0",
            f"{negative} ({negative/total*100:.1f}%)" if total > 0 else "0",
            f"{neutral} ({neutral/total*100:.1f}%)" if total > 0 else "0",
            f"R\$ {mcap_total:,.0f}",  # ✅ Corrigido
            f"R\$ {volume_total:,.0f}",  # ✅ Corrigido
            f"R\$ {avg_price:,.2f}",  # ✅ Corrigido
            f"R\$ {max_price:,.2f}",  # ✅ Corrigido
            f"R\$ {min_price:,.2f}",  # ✅ Corrigido
            f"{max_gain:+.2f}%",
            f"{max_loss:+.2f}%"
        ]
        
        stats_df = pd.DataFrame(stats)
        stats_df.to_excel(writer, sheet_name='Estatísticas', index=False)

    def _create_movers_sheet(self, writer, crypto_data):
        """Criar aba com maiores movimentações"""
        num_movers = min(20, len(crypto_data))
        
        # Maiores altas
        biggest_gains = sorted(crypto_data, key=lambda x: x['change_24h'], reverse=True)[:num_movers]
        gains_df = pd.DataFrame(biggest_gains)[['rank', 'name', 'symbol', 'price_brl', 'change_24h']]
        gains_df.columns = ['Rank', 'Nome', 'Símbolo', 'Preço (R\$)', 'Variação 24h (%)']  # ✅ Corrigido
        
        # Maiores baixas
        biggest_losses = sorted(crypto_data, key=lambda x: x['change_24h'])[:num_movers]
        losses_df = pd.DataFrame(biggest_losses)[['rank', 'name', 'symbol', 'price_brl', 'change_24h']]
        losses_df.columns = ['Rank', 'Nome', 'Símbolo', 'Preço (R\$)', 'Variação 24h (%)']  # ✅ Corrigido
        
        # Escrever em abas separadas
        gains_df.to_excel(writer, sheet_name='Maiores_Altas', index=False)
        losses_df.to_excel(writer, sheet_name='Maiores_Baixas', index=False)

    def _format_workbook(self, writer, total_records):
        """Formatar planilha - MÉTODO IMPLEMENTADO"""
        try:
            # Obter workbook
            workbook = writer.book
            
            # Formatação para cada aba
            for sheet_name in workbook.sheetnames:
                worksheet = workbook[sheet_name]
                
                # Estilo do cabeçalho
                header_font = Font(bold=True, color="FFFFFF")
                header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
                header_alignment = Alignment(horizontal="center", vertical="center")
                
                # Aplicar formatação no cabeçalho (primeira linha)
                if worksheet.max_row > 0:
                    for cell in worksheet[1]:
                        cell.font = header_font
                        cell.fill = header_fill
                        cell.alignment = header_alignment
                
                # Ajustar largura das colunas
                for column in worksheet.columns:
                    max_length = 0
                    column_letter = column[0].column_letter
                    
                    for cell in column:
                        try:
                            if len(str(cell.value)) > max_length:
                                max_length = len(str(cell.value))
                        except:
                            pass
                    
                    adjusted_width = min(max_length + 2, 50)  # Máximo 50 caracteres
                    worksheet.column_dimensions[column_letter].width = adjusted_width
                
                # Congelar primeira linha
                worksheet.freeze_panes = "A2"
            
            self.logger.info(f"Formatação aplicada para {total_records} registros")
            
        except Exception as e:
            self.logger.warning(f"Erro na formatação: {e}")