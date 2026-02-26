from typing import Dict, List, Optional
import re
import unicodedata
import time
import random
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from municipalities import SC_MUNICIPALITIES
from PIL import Image
import os


def _human_delay(min_seconds=0.5, max_seconds=2.0):
    """Adiciona um delay aleatório para simular comportamento humano"""
    time.sleep(random.uniform(min_seconds, max_seconds))


def _wait_for_backdrop_to_disappear(driver, timeout: int = 5):
    """
    Aguarda MuiBackdrop invisível desaparecer (se existir).
    Às vezes há um modal backdrop que bloqueia clicks.
    """
    try:
        backdrop = driver.find_element(By.CSS_SELECTOR, ".MuiBackdrop-root.MuiModal-backdrop")
        # Se encontrou, aguarda ele desaparecer
        WebDriverWait(driver, timeout).until(
            EC.invisibility_of_element(backdrop)
        )
        print(f"              [BACKDROP] Aguardado e desapareceu")
        _human_delay(0.5)
    except:
        # Se não encontrou ou timeout, tudo bem
        pass


def _send_escape_key(driver):
    """
    Envia tecla ESC usando ActionChains (mais confiável que driver.send_keys)
    """
    try:
        # Focar no body element primeiro
        body = driver.find_element(By.TAG_NAME, "body")
        actions = ActionChains(driver)
        actions.move_to_element(body).perform()
        actions.send_keys(Keys.ESCAPE).perform()
        print(f"              [ESC] Tecla ESC enviada com sucesso")
        _human_delay(0.5)
    except Exception as e:
        print(f"              [ESC] Erro ao enviar ESC: {e}")
        # Tenta com execute_script como fallback
        try:
            driver.execute_script("document.body.focus();")
            driver.execute_script("const event = new KeyboardEvent('keydown', {key: 'Escape', code: 'Escape', keyCode: 27, which: 27}); document.dispatchEvent(event);")
            print(f"              [ESC] ESC enviada via execute_script")
            _human_delay(0.5)
        except:
            pass


def _is_in_fullscreen(driver) -> bool:
    """
    Verifica se a tabela ainda está em fullscreen mode
    Procura por indicadores visuais que confirmam se está em fullscreen
    """
    try:
        # Verificar múltiplos indicadores
        # 1. Procurar elementos de fullscreen
        fullscreen_indicators = [
            "//div[contains(@class, 'qvt-expand')]",
            "//div[contains(@class, 'full-screen')]",
            "//div[contains(@class, 'fullscreen')]",
            "//*[@id='GRA_1'][contains(@class, 'qvt-expanded')]",
        ]
        
        for xpath in fullscreen_indicators:
            try:
                elem = driver.find_element(By.XPATH, xpath)
                if elem and elem.is_displayed():
                    return True
            except:
                continue
        
        # Se nenhum elemento fullscreen foi encontrado, não está em fullscreen
        return False
        
    except:
        return False


def _close_fullscreen_forcefully(driver, max_attempts: int = 1):
    """
    Tenta fechar fullscreen clicando no botão X/fechar e VERIFICA se realmente fechou
    """
    print("         > Procurando botão de fechar fullscreen...")
    
    for attempt in range(max_attempts):
        # Estratégia 1: Procurar botão com ID GRA_1_Col (collapse)
        try:
            close_btn = driver.find_element("id", "GRA_1_Col")
            driver.execute_script("arguments[0].scrollIntoView(true);", close_btn)
            _human_delay(0.3)
            driver.execute_script("arguments[0].click();", close_btn)
            print(f"         [OK] Botão GRA_1_Col clicado!")
            _human_delay(1.5)
            
            # VERIFICAR se realmente fechou
            if not _is_in_fullscreen(driver):
                print(f"         [CONFIRMADO] Fullscreen fechado com sucesso!")
                return True
            else:
                print(f"         [AVISO] Ainda está em fullscreen após clicar GRA_1_Col, tentando outras estratégias...")
        except Exception as e:
            print(f"         [X] GRA_1_Col falhou: {type(e).__name__}")
        
        # Estratégia 2: Procurar botão de fechar por XPath
        close_xpaths = [
            "//button[contains(@class, 'close')]",
            "//button[contains(@aria-label, 'close')]",
            "//button[contains(@title, 'Fechar')]",
            "//div[@class='qvt-toolbar']//button[last()]",
            "//button[contains(@onclick, 'collapse')]",
            "//div[contains(@class, 'qvt-expand')]//button",
        ]
        
        for xpath in close_xpaths:
            try:
                close_btn = driver.find_element(By.XPATH, xpath)
                if close_btn.is_displayed():
                    print(f"         > Tentando botão: {xpath}")
                    driver.execute_script("arguments[0].scrollIntoView(true);", close_btn)
                    _human_delay(0.2)
                    driver.execute_script("arguments[0].click();", close_btn)
                    print(f"         [OK] Botão clicado!")
                    _human_delay(1.5)
                    
                    # VERIFICAR se realmente fechou
                    if not _is_in_fullscreen(driver):
                        print(f"         [CONFIRMADO] Fullscreen fechado com sucesso!")
                        return True
            except:
                continue
        
        # Estratégia 3: Clicar em qualquer botão da toolbar
        try:
            buttons = driver.find_elements(By.XPATH, "//div[contains(@class, 'qvt-toolbar')]//button")
            if buttons:
                print(f"         > Encontrou {len(buttons)} botões na toolbar, tentando últimos 2...")
                for btn in buttons[-2:]:
                    try:
                        driver.execute_script("arguments[0].click();", btn)
                        print(f"         [OK] Botão clicado!")
                        _human_delay(1.5)
                        
                        # VERIFICAR se realmente fechou
                        if not _is_in_fullscreen(driver):
                            print(f"         [CONFIRMADO] Fullscreen fechado com sucesso!")
                            return True
                    except:
                        continue
        except:
            pass
        
        print(f"         [Tentativa {attempt + 1}] Fullscreen ainda aberto...")
        _human_delay(1.0)
    
    # Se chegou aqui, ligou para fechar mas ainda está aberto
    if _is_in_fullscreen(driver):
        print("         [ERRO!] Fullscreen NÃO FECHOU! Continuando mesmo assim...")
    else:
        print("         [OK] Fullscreen finalmente fechado")
    
    return False


MENU_HAMBURGER = "//a[contains(@class, 'cd-dropdown-trigger')]"
BTN_PAINEIS_CONTROLE = "//h3[contains(text(), 'Painéis Controle Interno')]"
BTN_ESFINGE_EXTRATO = "//div[@ng-click=\"QlinkAuth('ExtratosEsfinge')\"]"
BTN_EXTRATO_GERAL = "//button[@class='btn btn-light' and contains(text(), 'Extrato Geral')]"
FILTER_STATUS_OVERDUE = "//label[contains(., 'EM ATRASO')]/input"
BTN_APLICAR_FILTROS = "//button[contains(., 'Aplicar')]"
TABLE = "//table"
TABLE_HEADERS = ".//thead//th"
TABLE_ROWS = ".//tbody/tr"

MONTHS_PT = [
    "janeiro",
    "fevereiro",
    "março",
    "marco",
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


def _close_filter_panel():
    """Fecha o painel de filtro se estiver aberto"""
    pass  # Será sobrescrito pela classe


def _scroll_table_horizontal(driver, direction: str = "right", amount: int = 3):
    """
    Faz scroll horizontal na tabela pra centralizar as colunas de mês.
    
    Args:
        driver: Selenium WebDriver
        direction: "left" ou "right"
        amount: Quantidade de scroll
    """
    try:
        # Encontra a tabela (ou container com scroll)
        table = driver.find_element(By.CSS_SELECTOR, "[class*='table'], [class*='qvt'], .listContainer")
        
        # Faz scroll horizontal
        scroll_pixels = amount * 100
        if direction == "right":
            driver.execute_script(f"arguments[0].scrollLeft += {scroll_pixels}", table)
        else:
            driver.execute_script(f"arguments[0].scrollLeft -= {scroll_pixels}", table)
        
        print(f"              [SCROLL] Tabela moveu para {direction} ({scroll_pixels}px)")
        _human_delay(0.5)
        
    except Exception as e:
        print(f"              [SCROLL] Não conseguiu fazer scroll: {e}")


def analyze_screenshot_for_red(screenshot_path: str, tolerance: int = 5) -> bool:
    """
    Analisa uma screenshot procurando por pixels vermelho RGB(128, 0, 0).
    Retorna True se encontrou pixels vermelhos (indicando "Em Atraso").
    
    Args:
        screenshot_path: Caminho para a imagem PNG
        tolerance: Margem de tolerância para a cor (ex: 128±5 = 123-133)
    
    Returns:
        True se encontrou pixels vermelhos, False caso contrário
    """
    try:
        if not os.path.exists(screenshot_path):
            print(f"              [ERRO] Arquivo não existe: {screenshot_path}")
            return False
        
        img = Image.open(screenshot_path)
        pixels = img.load()
        width, height = img.size
        
        print(f"              [DEBUG] Imagem: {width}x{height}px")
        
        red_count = 0
        target_r, target_g, target_b = 128, 0, 0
        
        # Procurar por pixels com RGB aproximado a (128, 0, 0)
        for y in range(height):
            for x in range(width):
                pixel = pixels[x, y]
                
                if isinstance(pixel, tuple):
                    r = pixel[0]
                    g = pixel[1] if len(pixel) > 1 else 0
                    b = pixel[2] if len(pixel) > 2 else 0
                else:
                    continue
                
                # Verificar se está próximo a RGB(128, 0, 0)
                if (abs(r - target_r) <= tolerance and
                    abs(g - target_g) <= tolerance and
                    abs(b - target_b) <= tolerance):
                    red_count += 1
        
        has_red = red_count > 50  # Threshold: >50 pixels = tem vermelho
        
        print(f"              [ANÁLISE] {red_count} pixels vermelhos (threshold: 50)")
        print(f"              [RESULTADO] {('EM ATRASO' if has_red else 'ENVIADO')} ({red_count} pixels)")
        
        return has_red
    
    except Exception as e:
        print(f"              [ERRO] Erro ao analisar screenshot: {e}")
        return False


def navigate_and_collect(
    driver: WebDriver,
    timeout: int = 30,
    use_overdue_filter: bool = False,
    max_cities: int = None,
) -> Dict[str, Dict[str, str]]:
    """
    Navega até a página de Extrato Geral e coleta os dados.
    """
    _open_esfinge_extrato(driver, timeout)
    
    if use_overdue_filter:
        return _collect_data_by_city(driver, timeout, max_cities=max_cities)
    
    return _collect_status_table(driver, timeout)


def _open_esfinge_extrato(driver: WebDriver, timeout: int) -> None:
    import time
    
    menu = WebDriverWait(driver, timeout).until(
        EC.element_to_be_clickable((By.XPATH, MENU_HAMBURGER))
    )
    menu.click()
    
    paineis = WebDriverWait(driver, timeout).until(
        EC.element_to_be_clickable((By.XPATH, BTN_PAINEIS_CONTROLE))
    )
    paineis.click()
    
    print("Aguardando modal/backdrop desaparecer...")
    _human_delay(1.8, 2.5)
    try:
        WebDriverWait(driver, 10).until(
            EC.invisibility_of_element_located((By.CSS_SELECTOR, ".modal-backdrop"))
        )
        print("[OK] Modal backdrop desapareceu")
    except:
        print("[AVISO] Modal backdrop nao encontrado ou ja sumiu")
    
    _human_delay(0.8, 1.3)
    
    current_handles = set(driver.window_handles)

    btn = WebDriverWait(driver, timeout).until(
        EC.element_to_be_clickable((By.XPATH, BTN_ESFINGE_EXTRATO))
    )
    btn.click()

    WebDriverWait(driver, timeout).until(
        lambda d: len(d.window_handles) > len(current_handles)
    )

    new_handles = [h for h in driver.window_handles if h not in current_handles]
    if new_handles:
        driver.switch_to.window(new_handles[0])

    _human_delay(2.5, 3.5)
    
    print("Aguardando carregamento completo...")
    try:
        WebDriverWait(driver, 20).until(
            EC.invisibility_of_element_located((By.ID, "incodataLoader"))
        )
        print("[OK] Loader desapareceu")
    except:
        print("[AVISO] Loader nao encontrado ou ja sumiu")
    
    _human_delay(0.8, 1.3)
    
    # VERIFICAR SE CONTA ESTÁ INATIVA ANTES DE PROCURAR BOTÃO
    print("Verificando se a conta está ativa...")
    if _check_account_inactive(driver):
        print("[!!! ERRO !!!] CONTA DE ACESSO INATIVA!")
        print("[!!! ERRO !!!] Não é possível acessar o Extrato Geral com a conta desativada.")
        print("[!!! ERRO !!!] Solicite ao TCE para reativar sua conta de acesso.")
        raise Exception("CONTA INATIVA - Acesso negado ao e-Sfinge")
    
    print("[OK] Conta ativa - prosseguindo...")
    
    xpaths_extrato = [
        "//button[contains(text(), 'Extrato Geral')]",
        "//button[contains(., 'Extrato Geral')]",
        "//a[contains(text(), 'Extrato Geral')]",
        "//div[contains(text(), 'Extrato Geral')]/..",
    ]
    
    btn_found = False
    for xpath in xpaths_extrato:
        try:
            print(f"         Procurando botão Extrato Geral...")
            btn_extrato_geral = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, xpath))
            )
            btn_extrato_geral.click()
            print("[OK] Botão Extrato Geral clicado")
            btn_found = True
            break
        except:
            pass
    
    if not btn_found:
        print("[AVISO] XPaths não encontraram, tentando alternativa...")
        try:
            btns = driver.find_elements(By.TAG_NAME, "button")
            for btn in btns:
                if "Extrato" in btn.text and "Geral" in btn.text:
                    btn.click()
                    print("[OK] Botão encontrado por busca de texto")
                    btn_found = True
                    break
        except:
            pass
    
    if not btn_found:
        print("[AVISO] Nao conseguiu encontrar Extrato Geral, continuando...")
    
    _human_delay(3.0, 4.0)


def _collect_data_by_city(driver: WebDriver, timeout: int, max_cities: int = None) -> Dict[str, Dict[str, str]]:
    """
    Coleta dados CIDADE POR CIDADE para evitar problemas de performance do Qlik.
    """
    import time
    from datetime import datetime
    
    print("\n" + "="*70)
    print("COLETA DE DADOS - ESTRATÉGIA POR CIDADE")
    print("(Evita problemas de performance selecionando uma cidade por vez)")
    print("="*70)
    
    all_results: Dict[str, Dict[str, str]] = {}
    
    try:
        print("\n[PASSO] PASSO 1: Obtendo lista de cidades...")
        cities = _get_all_cities(driver, timeout)
        print(f"   [OK] {len(cities)} cidades encontradas")
        
        valid_cities = cities.copy()
        
        # Filtrar por cidade específica se fornecida
        cidade_especifica = kwargs.get('cidade_especifica', '')
        if cidade_especifica and cidade_especifica.strip():
            print(f"\n[FILTRO] Processando APENAS a cidade: {cidade_especifica}")
            valid_cities = [c for c in valid_cities if c.lower() == cidade_especifica.lower()]
            if not valid_cities:
                print(f"[ERRO] Cidade '{cidade_especifica}' não encontrada na lista!")
                print(f"[ERRO] Verifique a grafia e tente novamente.")
                return {}
        
        def normalize_for_sort(text):
            text = text.lower()
            text = unicodedata.normalize("NFKD", text)
            text = "".join(c for c in text if not unicodedata.combining(c))
            return text
        
        valid_cities.sort(key=normalize_for_sort)
        
        if max_cities is not None and max_cities > 0:
            valid_cities = valid_cities[:max_cities]
            print(f"   [TESTE] Limitando a {max_cities} cidade(s) para teste")
        
        print(f"   [OK] {len(valid_cities)} cidades válidas (lista Betha)")
        
        print(f"\n[PROCESSANDO] PASSO 2: Coletando dados de {len(valid_cities)} cidades...\n")
        
        for idx, city in enumerate(valid_cities, 1):
            print(f"   [{idx}/{len(valid_cities)}]   {city}...")
            
            try:
                print(f"      > Selecionando cidade no Ente...")
                if not _select_single_city(driver, city, timeout):
                    print("      [AVISO]  Falha ao selecionar cidade, pulando...")
                    continue
                _human_delay(0.5, 0.8)
                
                print(f"      > Selecionando Prefeitura Municipal...")
                if not _select_prefeitura_municipal(driver, timeout):
                    _close_filter_panel(driver)
                    if not _select_prefeitura_municipal(driver, timeout):
                        print("      [AVISO]  Falha ao selecionar Prefeitura, pulando...")
                        continue
                _human_delay(0.5, 0.8)
                
                data_by_month = {}
                for target_date in ["11/2025", "12/2025"]:
                    print(f"      > Selecionando data {target_date}...")
                    if not _select_single_date(driver, target_date, timeout):
                        _close_filter_panel(driver)
                        if not _select_single_date(driver, target_date, timeout):
                            print(f"      [AVISO]  Falha ao selecionar {target_date}, pulando...")
                            continue
                    _human_delay(1.0, 1.5)
                    
                    print(f"      > Coletando dados da tabela ({target_date})...")
                    city_data = _collect_city_data(driver, city, timeout, target_dates=[target_date])
                    
                    if city_data:
                        data_by_month.update(city_data)
                        print(f"      [OK] {len(city_data)} registro(s) coletado(s) para {target_date}")
                    else:
                        print(f"      [AVISO]  Nenhum dado encontrado para {target_date}")
                
                if data_by_month:
                    all_results[city] = data_by_month
                    print(f"      [OK] {len(data_by_month)} registro(s) coletado(s)")
                else:
                    print(f"      [AVISO]  Nenhum dado encontrado")
                
                _clear_filters(driver, timeout)
                _human_delay(0.5, 0.8)
                    
            except Exception as e:
                err_msg = str(e)
                if "invalid session id" in err_msg.lower():
                    print("      [ERRO] Sessão do navegador perdida. Encerrando coleta.")
                    break
                print(f"      [ERRO] Erro: {err_msg[:60]}")
                continue
        
        print("\n" + "="*70)
        print(f"[OK] COLETA COMPLETA: {len(all_results)} cidades com dados")
        print("="*70)
        
        return all_results
        
    except Exception as e:
        print(f"\n[ERRO] Erro fatal na coleta: {e}")
        import traceback
        traceback.print_exc()
        return {}


def _get_all_cities(driver: WebDriver, timeout: int) -> List[str]:
    """Retorna lista dos 295 municípios de Santa Catarina"""
    print("      [OK] Carregando lista de 295 municípios de Santa Catarina...")
    return SC_MUNICIPALITIES


def _check_account_inactive(driver: WebDriver) -> bool:
    """Verifica se a conta está inativa na página"""
    try:
        # Procurar por mensagens de conta inativa
        inactive_keywords = [
            "inativa", "inativo", "desativada", "desativado",
            "inactive", "deactivated", "suspended",
            "acesso negado", "acesso bloqueado", "sem permissão"
        ]
        
        page_text = driver.find_element(By.TAG_NAME, "body").text.lower()
        
        for keyword in inactive_keywords:
            if keyword in page_text:
                print(f"         [!!! AVISO !!!] CONTA INATIVA DETECTADA! Palavra-chave: '{keyword}'")
                return True
        
        # Procurar por elementos visuais de aviso (modal, alert, etc)
        try:
            alerts = driver.find_elements(By.XPATH, 
                "//div[contains(@class, 'alert-danger') or contains(@class, 'alert-warning')]"
                "//p[contains(text(), 'inativa') or contains(text(), 'inativo')]"
                "//span[contains(text(), 'inativa') or contains(text(), 'inativo')]"
            )
            if alerts:
                print(f"         [!!! AVISO !!!] CONTA INATIVA DETECTADA! {len(alerts)} alerta(s) visual(is) encontrado(s)")
                return True
        except:
            pass
        
        return False
    except Exception as e:
        print(f"         [AVISO] Erro ao verificar se conta está inativa: {e}")
        return False


def _extract_problem_description(driver: WebDriver, city_name: str, month_number: int) -> Optional[str]:
    """
    Extrai o problema específico da tabela e mapeia para um status válido da planilha
    
    Mapeamento dos nomes das colunas da tabela do site para status da planilha:
    - "Assinatura Balanceado do Razão" → "Em Atraso - Assinatura Balanceado da Receita"
    - "Execução Orçamentária" → "Em Atraso - Registros Contábeis"
    - "Registros Contábeis" → "Em Atraso - Registros Contábeis"
    - "Relação Folha/Liquidação" → "Em Atraso - Relação Folha/Liquidação"
    - "Relação Tributário/Cont. - Impostos" → "Em Atraso - Tributário"
    - "Relação Tributário/Cont. - Taxas" → "Em Atraso - Tributário"
    - "Situações de Obras/Serviços de Engenharia" → "Em Atraso - Oleos"
    - "Tributário" → "Em Atraso - Tributário"
    
    Returns:
        Status mapeado da planilha, ou None se não conseguir identificar
    """
    try:
        print(f"         > Procurando problema específico na tabela...")
        
        # Mapeamento EXATO: nomes das colunas da tabela do site → status da planilha
        PROBLEM_MAPPING = {
            # Assinatura
            "assinatura balanceado do razão": "Em Atraso - Assinatura Balanceado da Receita",
            "assinatura balanceado da razão": "Em Atraso - Assinatura Balanceado da Receita",
            "balanceado do razão": "Em Atraso - Assinatura Balanceado da Receita",
            
            # Execução Orçamentária
            "execução orçamentária": "Em Atraso - Registros Contábeis",
            "execucao orcamentaria": "Em Atraso - Registros Contábeis",
            "orçamentária": "Em Atraso - Registros Contábeis",
            
            # Registros Contábeis
            "registros contábeis": "Em Atraso - Registros Contábeis",
            "registros contabeis": "Em Atraso - Registros Contábeis",
            
            # Relação Folha/Liquidação
            "relação folha/liquidação": "Em Atraso - Relação Folha/Liquidação",
            "relacao folha/liquidacao": "Em Atraso - Relação Folha/Liquidação",
            "folha/liquidação": "Em Atraso - Relação Folha/Liquidação",
            
            # Relação Tributária - Impostos
            "relação tributário/cont. - impostos": "Em Atraso - Tributário",
            "relacao tributario/cont. - impostos": "Em Atraso - Tributário",
            "tributário - impostos": "Em Atraso - Tributário",
            "tributario - impostos": "Em Atraso - Tributário",
            
            # Relação Tributária - Taxas
            "relação tributário/cont. - taxas": "Em Atraso - Tributário",
            "relacao tributario/cont. - taxas": "Em Atraso - Tributário",
            "tributário - taxas": "Em Atraso - Tributário",
            "tributario - taxas": "Em Atraso - Tributário",
            
            # Situações de Obras/Serviços de Engenharia (mapeando para Óleos como fallback)
            "situações de obras": "Em Atraso - Oleos",
            "situacoes de obras": "Em Atraso - Oleos",
            "obras serviços engenharia": "Em Atraso - Oleos",
            
            # Tributário
            "tributário": "Em Atraso - Tributário",
            "tributario": "Em Atraso - Tributário",
        }
        
        # JavaScript para encontrar qual coluna tem valor em vermelho (problema)
        js_code = """
            var columnName = "";
            var redValue = null;
            
            // Procurar por células com valor "0" em vermelho (RGB 128, 0, 0)
            var cells = document.querySelectorAll('td, div[class*="cell"], th');
            
            for (var i = 0; i < cells.length; i++) {
                var cell = cells[i];
                var computedStyle = window.getComputedStyle(cell);
                var color = computedStyle.color;
                var text = (cell.textContent || "").trim();
                
                // Verificar se tem "0" em vermelho ou qualquer indicador de erro
                if (text === "0" || text.includes("0")) {
                    // Verificar cor: RGB(128, 0, 0) aparece como rgb(128, 0, 0)
                    if (color.includes("128") && color.includes("0, 0")) {
                        // Encontrou um "0" em vermelho, procurar o nome da coluna correspondente
                        var header = cell.closest('tr').querySelector('th');
                        if (!header) {
                            // Procurar no header acima
                            var allHeaders = document.querySelectorAll('th');
                            // Tentar encontrar pelo índice
                            var cellIndex = Array.from(cell.parentElement.children).indexOf(cell);
                            if (allHeaders[cellIndex]) {
                                columnName = allHeaders[cellIndex].textContent.trim();
                            }
                        } else {
                            columnName = header.textContent.trim();
                        }
                        break;
                    }
                }
            }
            
            // Se não encontrou "0" em vermelho, procurar qualquer célula colorida
            if (!columnName) {
                for (var i = 0; i < cells.length; i++) {
                    var cell = cells[i];
                    var style = cell.getAttribute('style') || '';
                    var classList = cell.className || '';
                    
                    // Procurar por RGB vermelho ou classes que indiquem erro
                    if (style.includes("rgb(128, 0, 0)") || classList.includes("error") || classList.includes("danger")) {
                        var text = (cell.textContent || "").trim();
                        // Procurar o header desta coluna
                        var headerCells = document.querySelectorAll('th, [role="columnheader"]');
                        for (var j = 0; j < headerCells.length; j++) {
                            var headerText = (headerCells[j].textContent || "").trim();
                            if (headerText.length > 5) {
                                columnName = headerText;
                                break;
                            }
                        }
                        break;
                    }
                }
            }
            
            return columnName || null;
        """
        
        result = driver.execute_script(js_code)
        if result:
            column_name = result.lower()
            print(f"         [ENCONTRADO] Coluna com problema: '{column_name}'")
            
            # Procurar pela melhor correspondência no dicionário
            for keyword, status in PROBLEM_MAPPING.items():
                if keyword in column_name or column_name in keyword:
                    print(f"         [✨ MAPEADO] '{column_name}' → '{status}'")
                    return status
            
            # Se não encontrou correspondência exata, tentar correspondência parcial
            for keyword, status in PROBLEM_MAPPING.items():
                if keyword.split()[0] in column_name.split():  # Comparar primeira palavra
                    print(f"         [✨ MAPEADO PARCIAL] '{column_name}' → '{status}'")
                    return status
            
            # Se não encontrou correspondência, registrar para debug
            print(f"         [⚠️ NÃO MAPEADO] Coluna não reconhecida: '{column_name}'")
            return "Em Atraso - Registros Contábeis"  # Default
        
        print(f"         [AVISO] Nenhuma coluna com problema encontrada")
        return None
        
    except Exception as e:
        print(f"         [AVISO] Erro ao extrair problema: {e}")
        return None


def _collect_city_data(driver: WebDriver, city_name: str, timeout: int, target_dates: Optional[List[str]] = None) -> Dict[str, str]:
    """Coleta dados de UM MÊS POR VEZ lendo DIRETO DO HTML (sem screenshot!)
    
    Args:
        target_dates: Lista com UM ÚNICO mês no formato ["11/2025"] ou ["12/2025"]
    
    Returns:
        Dicionário com APENAS um mês: {"novembro": "status"} ou {"dezembro": "status"}
    """
    try:
        # Extrair qual mês foi selecionado
        if not target_dates or len(target_dates) == 0:
            print("         [ERRO] target_dates não foi fornecido!")
            return {}
        
        target_date = target_dates[0]  # Ex: "11/2025" ou "12/2025"
        print(f"         > Processando apenas: {target_date}")
        
        # Extrair mês como número (11 ou 12)
        month_number = int(target_date.split("/")[0])
        
        # Converter para nome português
        months_pt = [
            "janeiro", "fevereiro", "março", "abril", "maio", "junho",
            "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"
        ]
        month_name = months_pt[month_number - 1]
        print(f"         > Mês em português: {month_name}")
        
        print("         > Aguardando carregamento da tabela...")
        _human_delay(2.5, 3.0)
        
        # VERIFICAR SE CONTA ESTÁ INATIVA
        print("         > Verificando se a conta está inativa...")
        if _check_account_inactive(driver):
            status = "Conta Inativa"
            print(f"         [!!! AVISO !!!] STATUS CONTA INATIVA para {month_name}!")
            return {month_name: status}
        
        print("         > Abrindo tabela em fullscreen...")
        try:
            fullscreen_btn = driver.find_element("id", "GRA_1_Exp")
            # Tentar scroll até o elemento estar visível
            driver.execute_script("arguments[0].scrollIntoView(true);", fullscreen_btn)
            _human_delay(0.5)
            
            # Tentar clicar normalmente
            try:
                fullscreen_btn.click()
                print("         [OK] Botão fullscreen clicado (método normal)")
            except:
                # Fallback: clicar via JavaScript
                print("         [FALLBACK] Tentando clicar via JavaScript...")
                driver.execute_script("arguments[0].click();", fullscreen_btn)
                print("         [OK] Botão fullscreen clicado (método JavaScript)")
            
            _human_delay(2.5, 3.0)
        except Exception as e:
            print(f"         [AVISO] Erro ao clicar fullscreen: {e}")
        
        # ESTRATÉGIA NOVA: Ler o status DIRETO DO HTML usando JavaScript
        print(f"         > Procurando status de {month_name} ({target_date}) lendo HTML...")
        
        status_found = None
        try:
            # JavaScript para procurar a célula do status e ler seu valor/cor
            js_code = f"""
                // Procurar por todas as células da tabela
                var cells = document.querySelectorAll('td, th, div[class*="cell"]');
                var statusValue = null;
                
                // Procurar pela data {month_number}/2025
                for (var i = 0; i < cells.length; i++) {{
                    var text = cells[i].textContent || '';
                    if (text.includes('{month_number}/2025')) {{
                        // Encontrou a célula do mês, agora procurar pelo status na mesma linha/coluna
                        var parent = cells[i].closest('tr') || cells[i].parentElement;
                        if (parent) {{
                            // Procurar pelo texto "Enviado", "Em Atraso", "Não Enviado"
                            var allCells = parent.querySelectorAll('td, div[class*="cell"]');
                            for (var j = 0; j < allCells.length; j++) {{
                                var cellText = allCells[j].textContent || '';
                                if (cellText.includes('Enviado') || cellText.includes('Atraso') || cellText.includes('Não')) {{
                                    statusValue = cellText.trim();
                                    // Se encontrou algo com cor, retornar
                                    var color = window.getComputedStyle(allCells[j]).color;
                                    console.log('Encontrou status: ' + statusValue + ' com cor: ' + color);
                                    break;
                                }}
                            }}
                        }}
                        break;
                    }}
                }}
                return statusValue;
            """
            
            result = driver.execute_script(js_code)
            if result:
                status_found = result.strip()
                print(f"         [OK] Status lido do HTML: '{status_found}'")
            else:
                print(f"         [AVISO] Não conseguiu ler status do HTML, usando método visual (screenshot)")
        
        except Exception as e:
            print(f"         [AVISO] Erro ao ler HTML: {e}")
        
        # Se não conseguiu ler do HTML, tira screenshot como fallback
        if not status_found:
            print(f"         > Tirando screenshot para {month_name} ({target_date}) (fallback)...")
            try:
                from pathlib import Path
                screenshots_dir = Path(__file__).parent / "screenshots"
                screenshots_dir.mkdir(exist_ok=True)
                screenshot_name = f"fullscreen_{city_name.replace(' ', '_')}_{target_date.replace('/', '-')}.png"
                screenshot_path = screenshots_dir / screenshot_name
                
                driver.save_screenshot(str(screenshot_path))
                print(f"         [OK] Screenshot salvo: {screenshot_name}")
                _human_delay(1.0)
                
                # Analisar screenshot
                print(f"         > Analisando screenshot para detectar cores...")
                has_red_cells = analyze_screenshot_for_red(str(screenshot_path))
                status_found = "Em Atraso" if has_red_cells else "Enviado"
                print(f"         [SCREENSHOT] Status detectado: '{status_found}'")
            except Exception as e:
                print(f"         [AVISO] Erro ao tirar screenshot: {e}")
                status_found = "Enviado"  # Default
        
        print("         > Fechando tabela fullscreen...")
        try:
            print(f"         > Status ANTES: em_fullscreen={_is_in_fullscreen(driver)}")
            
            # Usar a função que clica no botão de fechar
            _close_fullscreen_forcefully(driver, max_attempts=1)
            
            _human_delay(1.5)
            print(f"         > Status APÓS: em_fullscreen={_is_in_fullscreen(driver)}")
            
            if _is_in_fullscreen(driver):
                print("         [!] Fullscreen AINDA ABERTO!")
            else:
                print("         [OK] Fullscreen fechou")
            
        except Exception as e:
            print(f"         [AVISO] Erro ao fechar fullscreen: {e}")
            _human_delay(1.5)
            try:
                _send_escape_key(driver)
                _human_delay(1.5, 2.0)
            except:
                pass
        
        # Normalizar status para o que a planilha espera
        if not status_found:
            status_found = "Enviado"
        
        # Simplificar status - AGORA COM DETECÇÃO DE PROBLEMAS ESPECÍFICOS
        if "atraso" in status_found.lower() or "problema" in status_found.lower():
            # ✨ NOVO: Tentar extrair tipo específico do problema
            problem_status = _extract_problem_description(driver, city_name, month_number)
            
            if problem_status:
                # Encontrou problema mapeado - usar status específico da planilha
                status_final = problem_status
                print(f"         [✨ INTELIGENTE] Problema específico mapeado: '{status_final}'")
            else:
                # Não conseguiu identificar o tipo - usar primeiro "Em Atraso" genérico
                status_final = "Em Atraso - Registros Contábeis"  # Default
                print(f"         [!] Problema não identificado, usando padrão: Registros Contábeis")
        elif "enviado" in status_found.lower():
            status_final = "Enviado"
        elif "nao" in status_found.lower() or "não" in status_found.lower():
            status_final = "Não Enviado"
        else:
            status_final = status_found
        
        print(f"         > Status final de {month_name}: {status_final} (lido como: '{status_found}')")
        
        # Retornar APENAS este mês com seu status
        return {month_name: status_final}
    
    except Exception as e:
        print(f"         [ERRO] Erro ao coletar dados: {e}")
        import traceback
        traceback.print_exc()
        return {}


def _clear_filters(driver: WebDriver, timeout: int) -> None:
    """Limpa todos os filtros"""
    try:
        clear_btns = driver.find_elements(By.XPATH, "//button[contains(., 'Limpar')]")
        if clear_btns:
            clear_btns[0].click()
            _human_delay(1.0, 1.5)
    except:
        pass


def _close_filter_panel(driver: WebDriver, timeout: int = 3) -> None:
    """Tenta fechar qualquer painel de filtro aberto."""
    for _ in range(2):
        try:
            driver.find_element(By.TAG_NAME, "body").send_keys(Keys.ESCAPE)
        except Exception:
            pass
        _human_delay(0.2, 0.4)

    try:
        driver.find_element(By.TAG_NAME, "body").click()
    except Exception:
        pass

    try:
        WebDriverWait(driver, timeout).until(
            EC.invisibility_of_element_located((By.XPATH, "//input[contains(@placeholder, 'Pesquisar')]"))
        )
    except Exception:
        pass


def _row_is_selected(row) -> bool:
    aria_label = row.get_attribute("aria-label") or ""
    aria_selected = (row.get_attribute("aria-selected") or "").lower()
    return "Selecionado" in aria_label or aria_selected == "true"


def _select_single_city(driver: WebDriver, city_name: str, timeout: int) -> bool:
    """Seleciona apenas uma cidade específica"""
    
    try:
        _close_filter_panel(driver)
        _human_delay(0.8, 1.5)
        
        ente_title = None
        try:
            ente_title = driver.find_element(By.XPATH, "//h6[@aria-label='Ente']")
        except:
            try:
                ente_title = driver.find_element(By.XPATH, "//h6[contains(text(), 'Ente')]")
            except:
                try:
                    ente_title = driver.find_element(By.XPATH, "//*[@aria-label='Ente' or contains(text(), 'Ente')]")
                except:
                    print(f"         [ERRO] Não conseguiu encontrar o filtro Ente")
                    return False
        
        try:
            ente_title.click()
        except:
            driver.execute_script("arguments[0].click();", ente_title)
        
        _human_delay(1.2, 2.0)
        
        search_field = None
        try:
            search_field = WebDriverWait(driver, 3).until(
                EC.presence_of_element_located((By.XPATH, "//input[contains(@placeholder, 'Pesquisar')]"))
            )
        except:
            try:
                search_field = driver.find_element(By.XPATH, "//input[@type='text']")
            except:
                print(f"         [ERRO] Campo de busca não encontrado")
                return False
        
        search_field.clear()
        _human_delay(0.3, 0.5)
        search_field.send_keys(city_name)
        _human_delay(1.5, 2.5)
        
        # Estratégia 1: Busca com translate (acentos)
        try:
            city_upper = city_name.upper()
            city_row = WebDriverWait(driver, 5).until(
                EC.presence_of_element_located((By.XPATH, f"//div[@role='row'][contains(translate(@aria-label, 'abcdefghijklmnopqrstuvwxyzàáâãäåèéêëìíîïòóôõöùúûüç', 'ABCDEFGHIJKLMNOPQRSTUVWXYZÀÁÂÃÄÅÈÉÊËÌÍÎÏÒÓÔÕÖÙÚÛÜÇ'), '{city_upper}')]"))
            )
        except:
            # Estratégia 2: Busca simples
            try:
                city_row = WebDriverWait(driver, 3).until(
                    EC.presence_of_element_located((By.XPATH, f"//div[@role='row' and contains(., '{city_name}')]"))
                )
            except:
                # Estratégia 3: Busca parcial mais flexível (sem exatidão)
                try:
                    # Pegar apenas a primeira palavra ou prefixo do nome
                    search_term = city_name.split()[0] if ' ' in city_name else city_name[:5]
                    city_row = WebDriverWait(driver, 3).until(
                        EC.presence_of_element_located((By.XPATH, f"//div[@role='row'][contains(., '{search_term}')]"))
                    )
                    print(f"         [OK] Encontrada com busca parcial: '{search_term}'")
                except:
                    print(f"         [ERRO] Cidade '{city_name}' não encontrada após busca")
                    return False
            
        driver.execute_script("arguments[0].scrollIntoView(true);", city_row)
        _human_delay(0.3, 0.6)
        
        try:
            city_row.click()
        except:
            driver.execute_script("arguments[0].click();", city_row)
        
        _human_delay(0.8, 1.2)

        if not _row_is_selected(city_row):
            try:
                city_row.click()
            except:
                driver.execute_script("arguments[0].click();", city_row)
            _human_delay(0.5, 0.8)
        
        try:
            confirm_btn = WebDriverWait(driver, 3).until(
                EC.element_to_be_clickable((By.XPATH, "//button[@title='Confirmar seleção' or @data-testid='actions-toolbar-confirm']"))
            )
            confirm_btn.click()
            _human_delay(0.5, 0.8)
        except Exception as e:
            print(f"         [AVISO]  Não conseguiu clicar em Confirmar: {str(e)[:40]}")
        
        _human_delay(0.5, 0.8)
        _close_filter_panel(driver)

        return True
        
    except Exception as e:
        print(f"      [ERRO] Erro ao selecionar cidade: {str(e)[:60]}")
        return False


def _select_prefeitura_municipal(driver: WebDriver, timeout: int) -> bool:
    """Seleciona Prefeitura Municipal no filtro UG"""
    
    try:
        _close_filter_panel(driver)
        ug_title = driver.find_element(By.XPATH, "//h6[@aria-label='UG']")
        
        try:
            ug_title.click()
        except:
            driver.execute_script("arguments[0].click();", ug_title)
        
        _human_delay(1.2, 2.0)
        
        search_field = WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.XPATH, "//input[contains(@placeholder, 'Pesquisar')]"))
        )
        
        search_field.clear()
        _human_delay(0.3, 0.5)
        search_field.send_keys("Prefeitura Municipal")
        _human_delay(1.5, 2.5)
        
        try:
            pref_row = WebDriverWait(driver, 5).until(
                EC.presence_of_element_located((By.XPATH, "//div[@role='row'][contains(translate(@aria-label, 'abcdefghijklmnopqrstuvwxyz', 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'), 'PREFEITURA MUNICIPAL')]"))
            )
            
            driver.execute_script("arguments[0].scrollIntoView(true);", pref_row)
            _human_delay(0.3, 0.6)
            
            try:
                pref_row.click()
            except:
                driver.execute_script("arguments[0].click();", pref_row)
            
            _human_delay(0.8, 1.2)

            if not _row_is_selected(pref_row):
                try:
                    pref_row.click()
                except:
                    driver.execute_script("arguments[0].click();", pref_row)
                _human_delay(0.5, 0.8)
            
            try:
                confirm_btn = WebDriverWait(driver, 3).until(
                    EC.element_to_be_clickable((By.XPATH, "//button[@title='Confirmar seleção' or @data-testid='actions-toolbar-confirm']"))
                )
                confirm_btn.click()
                _human_delay(0.5, 0.8)
            except Exception as e:
                print(f"         [AVISO]  Não conseguiu clicar em Confirmar: {str(e)[:40]}")
        except Exception as e:
            print(f"         [AVISO]  Erro ao clicar no row Prefeitura: {str(e)[:60]}")
        
        _human_delay(0.5, 0.8)
        _close_filter_panel(driver)

        return True
        
    except Exception as e:
        print(f"      [ERRO] Erro ao selecionar Prefeitura: {str(e)[:60]}")
        return False


def _select_last_two_dates(driver: WebDriver, timeout: int) -> bool:
    """Seleciona especificamente 11/2025 e 12/2025 para testes"""
    
    try:
        _close_filter_panel(driver)
        _human_delay(0.5, 0.8)
        
        month_title = driver.find_element(By.XPATH, "//h6[@aria-label='Ano/Mês Referência Informação']")
        try:
            month_title.click()
        except:
            driver.execute_script("arguments[0].click();", month_title)
        
        _human_delay(1.5, 2.5)
        
        WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.XPATH, "//input[contains(@placeholder, 'Pesquisar')]"))
        )
        _human_delay(0.5, 0.8)
        
        all_rows = driver.find_elements(By.XPATH, "//div[@role='row']")
        target_date_rows = {}
        
        for row in all_rows:
            aria_label = row.get_attribute("aria-label") or ""
            if "11/2025" in aria_label:
                target_date_rows["11/2025"] = row
            elif "12/2025" in aria_label:
                target_date_rows["12/2025"] = row
        
        print(f"         [DEBUG] Encontradas datas: {list(target_date_rows.keys())}")
        
        selected = 0
        for date_str in ["12/2025", "11/2025"]:
            if date_str in target_date_rows:
                try:
                    row = target_date_rows[date_str]
                    driver.execute_script("arguments[0].scrollIntoView(true);", row)
                    _human_delay(0.3, 0.5)
                    row.click()
                    _human_delay(0.4, 0.7)
                    
                    aria_label = row.get_attribute("aria-label") or date_str
                    print(f"         [OK] Selecionado: {aria_label}")
                    selected += 1
                except Exception as e:
                    print(f"         [AVISO] Erro ao clicar em {date_str}: {str(e)[:40]}")
            else:
                print(f"         [AVISO] Data {date_str} não encontrada")
        
        if selected < 2:
            print(f"         [AVISO] Apenas {selected}/2 datas selecionadas")
        
        _human_delay(0.8, 1.2)
        try:
            confirm_btn = WebDriverWait(driver, 3).until(
                EC.element_to_be_clickable((By.XPATH, "//button[@title='Confirmar seleção']"))
            )
            confirm_btn.click()
            _human_delay(0.8, 1.2)
        except:
            pass
        
        _close_filter_panel(driver)
        return True
        
    except Exception as e:
        print(f"      [ERRO] Erro ao selecionar datas: {str(e)[:60]}")
        return False


def _select_single_date(driver: WebDriver, target_date: str, timeout: int) -> bool:
    """Seleciona APENAS um mês específico - limpa todos os outros primeiro"""
    try:
        print(f"      [TENTANDO] Selecionar apenas {target_date}...")
        
        # FECHAR qualquer painel aberto
        _close_filter_panel(driver)
        _human_delay(0.8, 1.2)
        
        # ABRIR filtro Ano/Mês
        month_title = driver.find_element(By.XPATH, "//h6[@aria-label='Ano/Mês Referência Informação']")
        try:
            month_title.click()
        except:
            driver.execute_script("arguments[0].click();", month_title)
        
        print(f"      > Filtro Ano/Mês aberto")
        _human_delay(1.5, 2.0)
        
        # LIMPAR TODAS as seleções anteriores
        print(f"      > Limpando seleções anteriores...")
        try:
            clear_btns = driver.find_elements(By.XPATH, 
                "//button[contains(@title, 'Limpar seleção') or "
                "contains(@title, 'Limpar') or "
                "@data-testid='actions-toolbar-clear' or "
                "contains(@aria-label, 'Limpar')]"
            )
            if clear_btns:
                clear_btns[0].click()
                print(f"      [OK] Botão 'Limpar' clicado")
                _human_delay(1.0, 1.5)
            else:
                print(f"      [AVISO] Botão Limpar não encontrado")
        except Exception as e:
            print(f"      [AVISO] Erro ao limpar: {e}")
        
        # Aguardar que o campo de busca apareça
        print(f"      > Aguardando campo de busca...")
        search_field = WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.XPATH, "//input[contains(@placeholder, 'Pesquisar')]"))
        )
        _human_delay(0.5, 0.8)
        
        # DIGITAR o mês alvo
        print(f"      > Digitando {target_date}...")
        search_field.clear()
        _human_delay(0.3, 0.5)
        search_field.send_keys(target_date)
        _human_delay(1.2, 1.8)
        
        # PROCURAR a linha (row) com exatamente este mês
        print(f"      > Procurando row para {target_date}...")
        all_rows = driver.find_elements(By.XPATH, "//div[@role='row']")
        target_row = None
        
        for row in all_rows:
            try:
                aria_label = row.get_attribute("aria-label") or ""
                if target_date in aria_label:
                    target_row = row
                    print(f"      [OK] Row encontrado: {aria_label}")
                    break
            except:
                pass
        
        if not target_row:
            print(f"      [ERRO] Row para {target_date} não encontrado!")
            _close_filter_panel(driver)
            return False
        
        # CLICAR no row
        print(f"      > Clicando no row...")
        try:
            driver.execute_script("arguments[0].scrollIntoView(true);", target_row)
            _human_delay(0.3, 0.5)
        except:
            pass
        
        try:
            target_row.click()
            _human_delay(0.5, 0.8)
        except:
            try:
                driver.execute_script("arguments[0].click();", target_row)
                _human_delay(0.5, 0.8)
            except:
                print(f"      [ERRO] Não conseguiu clicar no row")
                _close_filter_panel(driver)
                return False
        
        # CONFIRMAR a seleção
        print(f"      > Confirmando seleção...")
        try:
            confirm_btn = WebDriverWait(driver, 3).until(
                EC.element_to_be_clickable((By.XPATH, "//button[@title='Confirmar seleção']"))
            )
            confirm_btn.click()
            _human_delay(1.0, 1.5)
            print(f"      [OK] Seleção confirmada")
        except Exception as e:
            print(f"      [AVISO] Erro ao confirmar: {e}")
        
        # FECHAR o filtro
        _close_filter_panel(driver)
        _human_delay(0.5, 0.8)
        
        print(f"      [OK] {target_date} selecionado com sucesso!")
        return True
        
    except Exception as e:
        print(f"      [ERRO] Erro geral: {str(e)[:80]}")
        try:
            _close_filter_panel(driver)
        except:
            pass
        return False


def _collect_status_table(driver: WebDriver, timeout: int) -> Dict[str, Dict[str, str]]:
    """Coleta dados da tabela quando usa a estratégia sem filtros por cidade"""
    results: Dict[str, Dict[str, str]] = {}
    
    try:
        print("\n[AGUARDANDO] Aguardando tabela carregar...")
        table = WebDriverWait(driver, 60).until(
            EC.presence_of_element_located((By.XPATH, TABLE))
        )
        print("[OK] Tabela encontrada")
        
        return results
        
    except Exception as e:
        print(f"[ERRO] Erro ao coletar tabela: {str(e)[:80]}")
        return results
