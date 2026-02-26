from __future__ import annotations

from pathlib import Path
from typing import Dict
import json
import unicodedata
import re
import sys

import gspread
from google.oauth2.service_account import Credentials

from auth_google import authenticate


SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]

CREDENTIALS_FILE = Path(__file__).parent / "credentials.json"


def _find_credentials_file() -> Path:
    # Primeira tentativa: arquivo padrão na pasta sheets
    if CREDENTIALS_FILE.exists():
        return CREDENTIALS_FILE

    # Se rodando como EXE via PyInstaller
    if getattr(sys, 'frozen', False):
        # Procurar na pasta do EXE (_internal/sheets/)
        exe_dir = Path(sys.executable).parent
        for possible_location in [
            exe_dir / 'sheets' / 'tcebot-486920-fab94fd7eff3.json',
            exe_dir / 'tcebot-486920-fab94fd7eff3.json',
            Path(sys._MEIPASS) / 'sheets' / 'tcebot-486920-fab94fd7eff3.json',
            Path(getattr(sys, '_MEIPASS', '.')) / 'tcebot-486920-fab94fd7eff3.json',
        ]:
            if possible_location.exists():
                print(f"[SHEETS] Credenciais encontradas em: {possible_location}")
                return possible_location
    
    # Procurar em repo_root (dev mode)
    repo_root = Path(__file__).resolve().parents[1]
    candidates = sorted(repo_root.glob("tcebot-*.json"))
    for candidate in candidates:
        if candidate.is_file():
            print(f"[SHEETS] Credenciais encontradas em: {candidate}")
            return candidate

    return CREDENTIALS_FILE


def _normalize_text(value: str) -> str:
    value = value.strip().lower()
    value = " ".join(value.split())
    value = unicodedata.normalize("NFKD", value)
    value = "".join(c for c in value if not unicodedata.combining(c))
    return value


def _normalize_month_label(month_text: str, months_pt: list, debug: bool = False) -> str | None:
    if not month_text:
        return None

    normalized = _normalize_text(month_text)
    
    if debug:
        print(f"   [DEBUG_MONTH] Input: '{month_text}' → Normalized: '{normalized}'")

    for month in months_pt:
        if _normalize_text(month) == normalized:
            if debug:
                print(f"   [DEBUG_MONTH] Match exato: '{month}'")
            return month

    for month in months_pt:
        if _normalize_text(month) in normalized:
            if debug:
                print(f"   [DEBUG_MONTH] Match parcial: '{month}'")
            return month

    match = re.search(r"(\d{1,2})\s*/\s*(\d{2,4})", normalized)
    if match:
        month_num = int(match.group(1))
        if 1 <= month_num <= 12:
            result = months_pt[month_num - 1]
            if debug:
                print(f"   [DEBUG_MONTH] Match regex: mês {month_num} → '{result}'")
            return result
    
    if debug:
        print(f"   [DEBUG_MONTH] SEM MATCH!")

    return None


class GoogleSheetsClient:
    def __init__(self, spreadsheet_url: str):
        credentials_file = _find_credentials_file()
        if not credentials_file.exists():
            raise FileNotFoundError(
                f"Arquivo de credenciais não encontrado: {credentials_file}\n"
                "Crie as credenciais no Google Cloud Console e salve como credentials.json"
            )

        with open(credentials_file, "r", encoding="utf-8") as f:
            data = json.load(f)

        if data.get("type") == "service_account":
            creds = Credentials.from_service_account_file(
                str(credentials_file), scopes=SCOPES
            )
        else:
            creds = authenticate()

        self.client = gspread.authorize(creds)
        self.spreadsheet = self.client.open_by_url(spreadsheet_url)

    def update_status(
        self,
        status_by_city: Dict[str, Dict[str, str]],
        sheet_name: str = "Envio Contábil/Folha/AtosJuridicos/Tributário",
        header_row: int = 1,
        months_pt: list = None,
        status_ok: str = "OK",
        status_atraso: str = "Em Atraso - Vários problemas",
        debug: bool = True,
    ) -> None:
        if months_pt is None:
            months_pt = [
                "janeiro", "fevereiro", "março", "abril", "maio", "junho",
                "julho", "agosto", "setembro", "outubro", "novembro", "dezembro",
            ]

        ws = self.spreadsheet.worksheet(sheet_name)
        all_values = ws.get_all_values()

        def _find_header_row():
            for idx, row in enumerate(all_values):
                if not row:
                    continue
                candidate = [_normalize_text(h) for h in row]
                if "municipio" in candidate:
                    month_hits = sum(
                        1 for m in months_pt if _normalize_text(m) in candidate
                    )
                    if month_hits >= 3:
                        return idx + 1, candidate
            return None, None

        detected_header_row, detected_headers = _find_header_row()
        if detected_header_row is not None:
            header_row = detected_header_row
            headers = detected_headers
        else:
            if len(all_values) < header_row:
                raise ValueError(f"Planilha não possui linha {header_row}")
            headers = [_normalize_text(h) for h in all_values[header_row - 1]]

        municipio_col = None
        for idx, h in enumerate(headers):
            if h == "municipio":
                municipio_col = idx
                break

        if municipio_col is None:
            raise ValueError(
                f"Coluna 'Municipio' não encontrada na linha {header_row}"
            )

        month_cols = {}
        for month in months_pt:
            normalized = _normalize_text(month)
            if normalized in headers:
                month_cols[normalized] = headers.index(normalized)

        if not month_cols:
            raise ValueError("Nenhuma coluna de mês encontrada")

        if debug:
            print(f"[DEBUG] Linha de cabeçalho: {header_row}")
            print(f"[DEBUG] Coluna Municipio: {municipio_col + 1}")
            print(f"[DEBUG] Colunas de mês encontradas: {len(month_cols)}")
            print(f"[DEBUG] Primeiras 5 colunas normalizadas: {headers[:5]}")

        normalized_by_city = {}
        for city_name, city_status in status_by_city.items():
            city_key = _normalize_text(city_name)
            if not city_key:
                continue

            if debug:
                print(f"\n[DEBUG] Processando cidade: '{city_name}' → '{city_key}'")
                print(f"[DEBUG] Meses para processar: {list(city_status.keys())}") 

            month_map = {}
            for month_key, status in city_status.items():
                month_label = _normalize_month_label(month_key, months_pt, debug=debug)
                if month_label:
                    month_map[_normalize_text(month_label)] = status
                elif debug:
                    print(f"   [DEBUG] Mês '{month_key}' NÃO foi mapeado!")

            if month_map:
                normalized_by_city[city_key] = month_map
                if debug:
                    print(f"   [DEBUG] Meses mapeados: {month_map}")

        if debug:
            print(f"[DEBUG] Cidades coletadas: {len(status_by_city)}")
            print(f"[DEBUG] Cidades normalizadas com meses: {len(normalized_by_city)}")
            if normalized_by_city:
                print(f"[DEBUG] Primeiras cidades normalizadas: {list(normalized_by_city.keys())[:3]}")

        updates = []
        matched_rows = 0
        unmatched_cities = []
        
        if debug:
            print(f"\n[BUSCA] Localizando cidades na planilha usando find()...")
        
        for city_name in sorted(status_by_city.keys()):
            city_key = _normalize_text(city_name)
            if city_key not in normalized_by_city:
                continue
                
            city_status = normalized_by_city[city_key]
            
            # Procurar pela cidade na planilha usando find()
            try:
                cell = ws.find(city_name)
                if cell:
                    row_idx = cell.row - 1  # Converter para índice 0-based
                    
                    if debug:
                        print(f"\n[ENCONTRADA] '{city_name}' na linha {cell.row}")
                    
                    matched_rows += 1
                    
                    # Atualizar cada mês dessa cidade
                    for month_key, status in city_status.items():
                        col_idx = month_cols.get(month_key)
                        if col_idx is None:
                            if debug:
                                print(f"   [DEBUG] Mês '{month_key}' não tem coluna na planilha")
                            continue

                        if not status:
                            continue

                        normalized_status = _normalize_text(status)
                        cell_ref = gspread.utils.rowcol_to_a1(cell.row, col_idx + 1)
                        
                        # Mapear status coletado para status esperado na planilha
                        cell_value = status_ok  # Default
                        
                        if normalized_status in {"em atraso", "atraso", "problema", "em atraso - varios problemas"}:
                            cell_value = status_atraso
                        elif normalized_status in {"enviado", "ok"}:
                            cell_value = status_ok
                        else:
                            cell_value = status

                        updates.append({"range": cell_ref, "values": [[cell_value]]})
                        if debug:
                            print(f"   [UPDATE] {cell_ref} = {cell_value} (from: {status})")
                else:
                    unmatched_cities.append(city_name)
                    if debug:
                        print(f"\n[NAO ENCONTRADA] '{city_name}'")
                        
            except Exception as e:
                if debug:
                    print(f"\n[ERRO] Erro ao procurar '{city_name}': {str(e)[:60]}")
                unmatched_cities.append(city_name)
                continue

        if debug:
            print(f"\n[DEBUG] Cidades encontradas: {matched_rows}")
            print(f"[DEBUG] Atualizações preparadas: {len(updates)}")
            if unmatched_cities and len(unmatched_cities) <= 10:
                print(f"[DEBUG] Cidades NÃO encontradas: {unmatched_cities}")

        if updates:
            print(f"\n[OK] Atualizando {len(updates)} células na planilha...")
            ws.batch_update(updates, value_input_option="USER_ENTERED")
            print(f"[OK] {len(updates)} células atualizadas com sucesso!")
        else:
            print(f"\n[AVISO] Nenhuma atualização para fazer (nenhuma cidade foi encontrada)")

    def update_city_status(
        self,
        city_name: str,
        city_status: Dict[str, str],
        sheet_name: str = "Envio Contábil/Folha/AtosJuridicos/Tributário",
        header_row: int = 1,
        months_pt: list = None,
        status_ok: str = "Enviado",
        status_atraso: str = "Em Atraso - Vários problemas",
        debug: bool = False,
    ) -> None:
        """Atualiza o status de UMA ÚNICA CIDADE na planilha"""
        if months_pt is None:
            months_pt = [
                "janeiro", "fevereiro", "março", "abril", "maio", "junho",
                "julho", "agosto", "setembro", "outubro", "novembro", "dezembro",
            ]

        ws = self.spreadsheet.worksheet(sheet_name)
        all_values = ws.get_all_values()

        def _find_header_row():
            for idx, row in enumerate(all_values):
                if not row:
                    continue
                candidate = [_normalize_text(h) for h in row]
                if "municipio" in candidate:
                    month_hits = sum(
                        1 for m in months_pt if _normalize_text(m) in candidate
                    )
                    if month_hits >= 3:
                        return idx + 1, candidate
            return None, None

        detected_header_row, detected_headers = _find_header_row()
        if detected_header_row is not None:
            header_row = detected_header_row
            headers = detected_headers
        else:
            if len(all_values) < header_row:
                raise ValueError(f"Planilha não possui linha {header_row}")
            headers = [_normalize_text(h) for h in all_values[header_row - 1]]

        month_cols = {}
        for month in months_pt:
            normalized = _normalize_text(month)
            if normalized in headers:
                month_cols[normalized] = headers.index(normalized)

        if not month_cols:
            raise ValueError("Nenhuma coluna de mês encontrada")

        # Procurar pela cidade na planilha - PROCURA MANUAL MAIS PRECISA
        try:
            cell = None
            row_idx = None
            
            # Procurar manualmente pelas linhas de dados
            # Coluna C (index 2) tem o município, Coluna D (index 3) tem a entidade
            for idx, row in enumerate(all_values[3:], start=4):  # Começar da linha 4 (depois dos headers)
                if len(row) > 3:
                    municipality_col = row[2]  # Coluna C
                    entity_col = row[3]  # Coluna D
                    
                    # Procurar por "PREFEITURA MUNICIPAL DE <CIDADE>"
                    search_text_1 = f"PREFEITURA MUNICIPAL DE {city_name.upper()}"
                    search_text_2 = f"PREFEITURA MUNICIPAL {city_name.upper()}"
                    
                    if (search_text_1 in entity_col.upper() or 
                        search_text_2 in entity_col.upper() or
                        (city_name.upper() in municipality_col.upper() and 
                         "PREFEITURA" in entity_col.upper())):
                        # Encontrou a PREFEITURA dessa cidade
                        row_idx = idx
                        # Criar um objeto fake com row e col
                        class FakeCell:
                            def __init__(self, r, c):
                                self.row = r
                                self.col = c
                        cell = FakeCell(idx, 1)
                        
                        if debug:
                            print(f"   [OK] Encontrada PREFEITURA de {city_name} na linha {idx}")
                        break
            
            if not cell:
                print(f"   [!] Cidade '{city_name}' não encontrada - PULANDO")
                return  # Continua normal, não quebra
            
            # VALIDAÇÃO 1: Verificar que realmente encontrou uma prefeitura
            if cell.row <= len(all_values):
                row_data = all_values[cell.row - 1]
                if len(row_data) > 3:
                    entity_check = row_data[3].upper() if len(row_data) > 3 else ""
                    if "PREFEITURA" not in entity_check:
                        print(f"   [!] Linha {cell.row} não é PREFEITURA ({entity_check}) - PULANDO")
                        return
            
            updates = []
            for month_name, status in city_status.items():
                month_key = _normalize_text(month_name)
                col_idx = month_cols.get(month_key)
                
                if col_idx is None:
                    print(f"   [!] Mês '{month_name}' não tem coluna - PULANDO")
                    continue

                if not status:
                    continue

                normalized_status = _normalize_text(status)
                cell_ref = gspread.utils.rowcol_to_a1(cell.row, col_idx + 1)
                
                # Mapear status
                if "atraso" in normalized_status or "problema" in normalized_status:
                    cell_value = status_atraso
                else:
                    cell_value = status_ok
                
                # LER VALOR ATUAL DA CÉLULA - com validação
                try:
                    current_value = ""
                    if cell.row - 1 < len(all_values) and col_idx < len(all_values[cell.row - 1]):
                        current_value = all_values[cell.row - 1][col_idx].strip()
                    
                    # VALIDAÇÃO 2: Antes de atualizar, verificar que é realmente diferente
                    if current_value != cell_value:
                        updates.append({"range": cell_ref, "values": [[cell_value]]})
                        if debug:
                            print(f"   [UPDATE] {cell_ref}: '{current_value}' → '{cell_value}'")
                    else:
                        if debug:
                            print(f"   [OK] {month_name}: já é '{cell_value}'")
                
                except Exception as e:
                    # Se erro ao ler, atualiza mesmo assim (fallback)
                    if debug:
                        print(f"   [FALLBACK] Erro ao ler: {e}, atualizando mesmo assim")
                    updates.append({"range": cell_ref, "values": [[cell_value]]})
            
            if updates:
                try:
                    ws.batch_update(updates, value_input_option="USER_ENTERED")
                    print(f"   [OK] {len(updates)} célula(s) atualizada(s) para {city_name}")
                except Exception as e:
                    print(f"   [ERRO] Falha ao atualizar planilha: {str(e)[:100]}")
            else:
                if debug:
                    print(f"   [OK] Nenhuma mudança para {city_name}")

            if debug:
                print(f"   [DEBUG_CELL] Total de updates a fazer: {len(updates)}")
                for update in updates:
                    print(f"      - {update}")
            
            if updates:
                ws.batch_update(updates, value_input_option="USER_ENTERED")
                if debug:
                    print(f"   [OK] {len(updates)} célula(s) atualizada(s) para {city_name}")
            else:
                if debug:
                    print(f"   [OK] Nenhuma mudança para {city_name}")
        except Exception as e:
            if debug:
                print(f"   [ERRO] Erro ao atualizar {city_name}: {str(e)[:200]}")


