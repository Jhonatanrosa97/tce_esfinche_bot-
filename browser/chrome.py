from __future__ import annotations

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import sys


def get_driver(headless: bool = False) -> webdriver.Chrome:
    print(f"\n[CHROME] Inicializando Chrome...")
    print(f"[CHROME] Headless: {headless}")
    print(f"[CHROME] Python: {sys.executable}")
    
    try:
        options = Options()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--start-maximized")
        options.add_argument("--disable-notifications")
        options.add_argument("--disable-popup-blocking")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        
        # User-Agent real (Chrome normal no Windows)
        options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
        
        # Esconder que é um bot - ANTI-DETECÇÃO
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_experimental_option("excludeSwitches", ["enable-automation", "enable-logging"])
        options.add_experimental_option('useAutomationExtension', False)
        
        # Preferências adicionais para parecer humano
        prefs = {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.default_content_setting_values.notifications": 2,
        }
        options.add_experimental_option("prefs", prefs)

        print(f"[CHROME] Criando driver...")
        driver = webdriver.Chrome(options=options)
        print(f"[CHROME] ✅ Chrome iniciado com sucesso!")
        
        driver.implicitly_wait(2)
        
        # Remover propriedades que identificam Selenium
        driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        driver.execute_script("Object.defineProperty(navigator, 'plugins', {get: () => [1, 2, 3, 4, 5]})")
        driver.execute_script("Object.defineProperty(navigator, 'languages', {get: () => ['pt-BR', 'pt', 'en-US', 'en']})")
        
        # Permissions API - parecer navegador real
        try:
            driver.execute_script("""
                const originalQuery = window.navigator.permissions.query;
                window.navigator.permissions.query = (parameters) => (
                    parameters.name === 'notifications' ?
                        Promise.resolve({ state: Notification.permission }) :
                        originalQuery(parameters)
                );
            """)
        except:
            pass  # Algumas versões do Chrome não permitem isso
        
        return driver
    
    except Exception as e:
        print(f"[CHROME] ❌ ERRO ao inicializar Chrome: {e}")
        import traceback
        traceback.print_exc()
        raise
