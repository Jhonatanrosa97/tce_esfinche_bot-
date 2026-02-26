from __future__ import annotations

import time
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


TCE_URL = "https://virtual.tce.sc.gov.br/web/#/home"


def access_and_wait_login(driver: WebDriver, timeout: int = 300) -> None:
    print(f"\n[LOGIN] Acessando TCE E-Sfinge...")
    print(f"[LOGIN] URL: {TCE_URL}")
    
    try:
        driver.get(TCE_URL)
        print(f"[LOGIN] ✅ Página carregada com sucesso!")
    except Exception as e:
        print(f"[LOGIN] ❌ ERRO ao carregar página: {e}")
        import traceback
        traceback.print_exc()
        raise

    print(f"\n[LOGIN] ⏳ Aguardando login manual (até {timeout} segundos)...")
    print(f"[LOGIN] Instruções:")
    print(f"  1. Chrome já deve estar aberto")
    print(f"  2. Faça o login com suas credenciais de prefeitura")
    print(f"  3. Bot continuará automaticamente após detectar login")

    # Aguardar o menu hambúrguer aparecer (indica login completo)
    try:
        print(f"[LOGIN] Procurando token de login...")
        WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located((By.XPATH, "//a[contains(@class, 'cd-dropdown-trigger')]"))
        )
        print(f"[LOGIN] ✅ Login detectado automaticamente!")
    except Exception as e:
        print(f"[LOGIN] ⚠️  Timeout aguardando login elemento: {e}")
        print(f"[LOGIN] ⚠️  Continuando mesmo assim...")

    # Pequena pausa para estabilizar sessão
    time.sleep(2)
    print(f"[LOGIN] ✅ Sessão estabilizada - continuando...")
