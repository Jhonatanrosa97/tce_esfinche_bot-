"""
Bot TCE E-Sfinge v1.0.0
Automatizador de coleta de dados de municípios do TCE E-Sfinge

Desenvolvido por: Jhonatan Rosa
Email comercial: Jhonatan.oliveira@betha.com.br
Email pessoal: Jhonatan_btm@hotmail.com
Data: Fevereiro 2026

Propriedade intelectual reservada © 2026
"""

from __future__ import annotations

import logging
import sys
import json
import time
from datetime import datetime
from pathlib import Path
import os
from browser.chrome import get_driver
from login_tce import access_and_wait_login
from esfinge_extrato import navigate_and_collect
from sheets.google_sheets import GoogleSheetsClient

# Configurar logging - usar AppData do usuário para evitar problemas de permissão
log_dir = Path(os.environ.get('APPDATA', Path.home())) / 'BotTCE'
log_dir.mkdir(exist_ok=True, parents=True)
log_file = log_dir / f"bot_run_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(str(log_file)),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)


def load_config():
    """Carrega configuração do config.json - procura em AppData (permissão de escrita)"""
    # Usar AppData para config (mesmo lugar onde interface.py salva)
    config_file = Path(os.environ.get('APPDATA', Path.home())) / 'BotTCE' / "config.json"
    
    if not config_file.exists():
        logger.warning("config.json não encontrado, usando padrões")
        return {
            "mes_inicio": "11/2025",
            "mes_fim": "12/2025",
            "max_cidades": 10,
            "fast_mode": True,
            "spreadsheet_id": "1AYJMoVHSm_Mr16rT-BXbUDn2Rs-4ydPGOzzyRbLfNzw"
        }
    
    with open(config_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    return {
        "mes_inicio": data.get("datas", {}).get("mes_inicio", "11/2025"),
        "mes_fim": data.get("datas", {}).get("mes_fim", "12/2025"),
        "max_cidades": data.get("execucao", {}).get("max_cidades", None),
        "cidade_especifica": data.get("execucao", {}).get("cidade_especifica", ""),
        "fast_mode": data.get("execucao", {}).get("fast_mode", True),
        "spreadsheet_id": data.get("google_sheets", {}).get("spreadsheet_id", "1AYJMoVHSm_Mr16rT-BXbUDn2Rs-4ydPGOzzyRbLfNzw")
    }


def gerar_meses(mes_inicio: str, mes_fim: str) -> list:
    """
    Gera lista de meses entre data inicial e final
    Formato: "05/2025" -> ["05/2025", "06/2025", ..., "12/2025"]
    """
    from dateutil.rrule import rrule, MONTHLY
    
    try:
        mes_inicio_int = int(mes_inicio.split("/")[0])
        ano_inicio = int(mes_inicio.split("/")[1])
        mes_fim_int = int(mes_fim.split("/")[0])
        ano_fim = int(mes_fim.split("/")[1])
        
        # Converter para data
        from datetime import date
        data_inicio = date(ano_inicio, mes_inicio_int, 1)
        data_fim = date(ano_fim, mes_fim_int, 1)
        
        # Gerar meses
        meses = []
        for dt in rrule(MONTHLY, dtstart=data_inicio, until=data_fim):
            mes = f"{dt.month:02d}/{dt.year}"
            meses.append(mes)
        
        return meses
    except Exception as e:
        logger.error(f"Erro ao gerar meses: {e}. Usando padrão.")
        return ["11/2025", "12/2025"]


SHEET_NAME = "Envio Contábil/Folha/AtosJuridicos/Tributário"
HEADER_ROW = 1

MONTHS_PT = [
    "janeiro",
    "fevereiro",
    "março",
    "abril",
    "maio",
    "junho",
    "julho",
    "agosto",
    "setembro",
    "outubro",
    "novembro",
    "dezembro",
]

STATUS_OK = "Enviado"
STATUS_ATRASO = "Em Atraso - Vários problemas"


def main() -> None:
    driver = get_driver(headless=False)
    sheets_client = None
    
    # Carregar configuração
    config = load_config()
    meses = gerar_meses(config["mes_inicio"], config["mes_fim"])

    try:
        logger.info("=== INICIANDO ROBÔ TCE E-SFINGE ===")
        logger.info(f"Período: {config['mes_inicio']} até {config['mes_fim']}")
        logger.info(f"Meses a processar: {meses}")
        logger.info(f"Modo rápido: {config['fast_mode']}")
        print("Aguardando login manual...")
        
        access_and_wait_login(driver)
        
        logger.info("Login concluído, inicializando Google Sheets...")
        # Construir URL a partir do spreadsheet_id
        spreadsheet_url = f"https://docs.google.com/spreadsheets/d/{config['spreadsheet_id']}/edit"
        sheets_client = GoogleSheetsClient(spreadsheet_url)
        
        logger.info("Iniciando coleta e atualização de dados do e-Sfinge...")
        
        navigate_and_collect_and_update(
            driver=driver,
            sheets_client=sheets_client,
            use_overdue_filter=True,
            max_cities=config["max_cidades"],
            fast_mode=config["fast_mode"],
            meses=meses,  # NOVO: Passar meses do config
            sheet_name=SHEET_NAME,
            header_row=HEADER_ROW,
            months_pt=MONTHS_PT,
            status_ok="Enviado",
            status_atraso="Em Atraso - Vários problemas",
        )
        
        logger.info("[OK] Processo concluído com sucesso!")
        print(f"\n[OK] Processo concluído com sucesso!")
        
    except Exception as e:
        logger.error(f"[ERRO] {e}", exc_info=True)
        print(f"\n[ERRO] {e}")
        import traceback
        traceback.print_exc()
    finally:
        logger.info("Encerrando navegador...")
        print("[OK] Fechando Chrome automaticamente...")
        time.sleep(2)  # Pequeno delay para visualizar resultados
        driver.quit()
        print("[OK] Navegador fechado. Programa encerrado.")


def navigate_and_collect_and_update(
    driver,
    sheets_client,
    use_overdue_filter: bool = False,
    max_cities: int = None,
    fast_mode: bool = False,
    meses: list = None,  # NOVO: Lista de meses do config
    sheet_name: str = "Envio Contábil/Folha/AtosJuridicos/Tributário",
    header_row: int = 1,
    months_pt: list = None,
    status_ok: str = "Enviado",
    status_atraso: str = "Em Atraso - Vários problemas",
):
    """
    Coleta dados de cada cidade e atualiza planilha imediatamente
    """
    from esfinge_extrato import (
        _open_esfinge_extrato,
        _get_all_cities,
        _select_single_city,
        _select_prefeitura_municipal,
        _select_single_date,
        _collect_city_data,
        _clear_filters,
        _close_filter_panel,
        _human_delay,
    )
    import time
    import unicodedata
    
    if months_pt is None:
        months_pt = MONTHS_PT
    
    if meses is None:
        meses = ["11/2025", "12/2025"]  # Padrão se não fornecido
    
    # Configurar timeouts e delays baseado em fast_mode
    timeout = 60  # Timeout do Selenium
    
    if fast_mode:
        logger.info("🚀 MODO RÁPIDO ATIVADO - Reduzindo delays!")
        # Delays reduzidos: 70% mais rápido
        def quick_delay(min_s=0.1, max_s=0.2):
            _human_delay(min_s, max_s)
        table_load_delay = 0.5  # Era 1.5
    else:
        logger.info("⏱️  MODO NORMAL - Com delays de humanização")
        quick_delay = _human_delay
        table_load_delay = 1.5
    
    # Abrir e-Sfinge
    _open_esfinge_extrato(driver, timeout)
    
    cities = _get_all_cities(driver, timeout)
    
    # Ordenar cidades ignorando acentos
    def normalize_for_sort(text):
        text = text.lower()
        text = unicodedata.normalize("NFKD", text)
        text = "".join(c for c in text if not unicodedata.combining(c))
        return text
    
    cities.sort(key=normalize_for_sort)
    
    if max_cities is not None and max_cities > 0:
        cities = cities[:max_cities]
    
    print(f"\n{'='*70}")
    print(f"COLETANDO E ATUALIZANDO: {len(cities)} cidades")
    print(f"{'='*70}\n")
    
    logger.info(f"Iniciando coleta de {len(cities)} cidades. Timeout: {timeout}s")
    
    success_count = 0
    error_count = 0
    
    for idx, city in enumerate(cities, 1):
        try:
            print(f"\n[{idx}/{len(cities)}] {city}")
            logger.info(f"[{idx}/{len(cities)}] INICIANDO: {city}")
            print("   > Selecionando cidade...")
            
            if not _select_single_city(driver, city, timeout):
                print("   [AVISO] Falha ao selecionar cidade, pulando...")
                continue
            quick_delay()
            
            print("   > Selecionando Prefeitura Municipal...")
            if not _select_prefeitura_municipal(driver, timeout):
                try:
                    _close_filter_panel(driver)
                except:
                    pass
                if not _select_prefeitura_municipal(driver, timeout):
                    print("   [AVISO] Falha ao selecionar Prefeitura, pulando...")
                    continue
            quick_delay()
            
            # PROCESSAR 1 MÊS POR VEZ
            city_data = {}
            for target_date in meses:  # Usar meses do config
                try:
                    print(f"   > Selecionando e coletando dados de {target_date}...")
                    
                    # Selecionar apenas este mês
                    if not _select_single_date(driver, target_date, timeout):
                        _close_filter_panel(driver)
                        if not _select_single_date(driver, target_date, timeout):
                            print(f"   [AVISO] Falha ao selecionar {target_date}")
                            continue
                    
                    print(f"      Esperando tabela carregar...")
                    _human_delay(table_load_delay)
                    
                    # Coletar dados APENAS deste mês
                    print(f"      Extraindo status de {target_date}...")
                    month_data = _collect_city_data(driver, city, timeout, target_dates=[target_date])
                    
                    # Adicionar ao resultado
                    if month_data:
                        city_data.update(month_data)
                        print(f"   [OK] {target_date}: {month_data}")
                    else:
                        print(f"   [AVISO] Nenhum dado para {target_date}")
                    
                    # Limpar filtro antes do próximo mês
                    _close_filter_panel(driver)
                    
                except Exception as e:
                    print(f"   [ERRO] Erro ao processar {target_date}: {str(e)[:60]}")
                    try:
                        _close_filter_panel(driver)
                    except:
                        pass
                    continue
            
            if city_data:
                print(f"   [OK] Dados coletados: {city_data}")
                
                # ATUALIZAR PLANILHA IMEDIATAMENTE
                print("   > Atualizando planilha...")
                try:
                    sheets_client.update_city_status(
                        city_name=city,
                        city_status=city_data,
                        sheet_name=sheet_name,
                        header_row=header_row,
                        months_pt=months_pt,
                        status_ok=status_ok,
                        status_atraso=status_atraso,
                        debug=False,  # Reduzir spam de debug
                    )
                    print("   [OK] Planilha atualizada com sucesso!")
                    logger.info(f"[{idx}/{len(cities)}] ✅ SUCESSO: {city}")
                    success_count += 1
                except Exception as e:
                    print(f"   [ERRO] Erro ao atualizar planilha: {str(e)[:80]}")
                    logger.error(f"[{idx}/{len(cities)}] ❌ ERRO ao atualizar: {city}: {str(e)[:80]}")
                    error_count += 1
            else:
                print(f"   [AVISO] Nenhum dado coletado para {city}")
                logger.warning(f"[{idx}/{len(cities)}] ⚠️  Sem dados: {city}")
                error_count += 1
            
            # Limpar filtros
            try:
                _clear_filters(driver, timeout)
            except Exception as e:
                print(f"   [AVISO] Erro ao limpar filtros: {str(e)[:60]}")
            
            quick_delay()
                
        except Exception as e:
            err_msg = str(e)
            if "invalid session id" in err_msg.lower():
                print("   [ERRO] Sessão do navegador perdida. Encerrando.")
                logger.critical("Sessão do navegador perdida!")
                break
            print(f"   [ERRO] {err_msg[:60]}")
            logger.error(f"[{idx}/{len(cities)}] ❌ EXCEÇÃO: {city}: {err_msg[:80]}")
            error_count += 1
            continue
    
    print(f"\n{'='*70}")
    print(f"[OK] PROCESSO FINALIZADO")
    print(f"✅ Sucesso: {success_count} | ❌ Erros: {error_count}")
    print(f"{'='*70}")
    logger.info(f"PROCESSO ENCERRADO - Sucesso: {success_count}, Erros: {error_count}")


if __name__ == "__main__":
    main()
