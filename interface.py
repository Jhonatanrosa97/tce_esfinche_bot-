"""
Bot TCE E-Sfinge v1.0.0 - Interface Web
Automatizador de coleta de dados de municípios

Desenvolvido por: Jhonatan Rosa
Email comercial: Jhonatan.oliveira@betha.com.br
Email pessoal: Jhonatan_btm@hotmail.com

Interface Flask: http://localhost:5000
Propriedade intelectual reservada © 2026
"""

from flask import Flask, render_template, request, jsonify
import json
import os
from pathlib import Path
import threading
import sys

# Detectar se rodando como EXE (PyInstaller)
if getattr(sys, 'frozen', False):
    # Rodando como EXE - usar _internal (PyInstaller extrai aqui)
    BASE_DIR = Path(sys.executable).parent
    TEMPLATE_DIR = BASE_DIR / "templates"
else:
    # Rodando como script Python
    BASE_DIR = Path(__file__).parent
    TEMPLATE_DIR = BASE_DIR / "templates"

app = Flask(__name__, template_folder=str(TEMPLATE_DIR))
PROJECT_DIR = BASE_DIR

# Usar AppData para config (tem permissão de escrita)
CONFIG_DIR = Path(os.environ.get('APPDATA', Path.home())) / 'BotTCE'
CONFIG_DIR.mkdir(exist_ok=True, parents=True)
CONFIG_FILE = CONFIG_DIR / "config.json"

# Rastrear driver Selenium ativo para poder fechá-lo corretamente
active_driver = None
driver_lock = threading.Lock()


def load_config():
    """Carrega configuração atual"""
    if CONFIG_FILE.exists():
        with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}


def save_config(data):
    """Salva configuração"""
    with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


@app.route('/')
def index():
    """Página principal"""
    config = load_config()
    return render_template('index.html', config=config)


@app.route('/api/config', methods=['GET'])
def get_config():
    """Retorna configuração atual"""
    config = load_config()
    return jsonify(config)


@app.route('/api/config', methods=['POST'])
def update_config():
    """Atualiza configuração"""
    try:
        data = request.json
        print(f"[API] Recebido: {data}")
        
        config = load_config()
        
        # Atualizar datas
        if 'datas' in data:
            if 'datas' not in config:
                config['datas'] = {}
            config['datas']['mes_inicio'] = data['datas'].get('mes_inicio')
            config['datas']['mes_fim'] = data['datas'].get('mes_fim')
            print(f"[API] Datas salvas: {config['datas']}")
        
        # Atualizar execução
        if 'execucao' in data:
            if 'execucao' not in config:
                config['execucao'] = {}
            config['execucao']['max_cidades'] = data['execucao'].get('max_cidades')
            config['execucao']['fast_mode'] = data['execucao'].get('fast_mode', True)
            config['execucao']['cidade_especifica'] = data['execucao'].get('cidade_especifica', '').strip()
            print(f"[API] Execução salva: {config['execucao']}")
        
        # Atualizar Google Sheets
        if 'google_sheets' in data:
            if 'google_sheets' not in config:
                config['google_sheets'] = {}
            config['google_sheets']['spreadsheet_id'] = data['google_sheets'].get('spreadsheet_id')
            print(f"[API] Google Sheets salvo: {config['google_sheets']}")
        
        save_config(config)
        print("[API] ✅ Configuração salva com sucesso!")
        return jsonify({"status": "ok", "message": "Configuracao salva com sucesso!"})
    
    except Exception as e:
        print(f"[API] ❌ ERRO: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({"status": "erro", "message": f"Erro ao salvar: {str(e)}"}), 400



@app.route('/api/testar-planilha', methods=['POST'])
def testar_planilha():
    """Testa conexão com a planilha Google Sheets"""
    try:
        data = request.json
        spreadsheet_id = data.get('spreadsheet_id', '').strip()
        
        if not spreadsheet_id:
            return jsonify({
                "status": "erro",
                "message": "ID da planilha não fornecido"
            }), 400
        
        print(f"\n[TESTE] Testando conexão com planilha: {spreadsheet_id}")
        
        try:
            from sheets.google_sheets import GoogleSheetsClient
            
            # Tenta conectar à planilha
            spreadsheet_url = f"https://docs.google.com/spreadsheets/d/{spreadsheet_id}/edit"
            sheets_client = GoogleSheetsClient(spreadsheet_url)
            
            print(f"[TESTE] ✅ Conexão bem-sucedida!")
            
            return jsonify({
                "status": "ok",
                "message": "✅ Planilha acessível! ID válido e permissão concedida.",
                "spreadsheet_id": spreadsheet_id
            })
        
        except PermissionError as e:
            print(f"[TESTE] ❌ SEM PERMISSÃO: {e}")
            return jsonify({
                "status": "erro",
                "message": "❌ SEM PERMISSÃO! Email de serviço não tem acesso.\n→ Solicitação de acesso deve ser feita ao time de Sistemas Internos.\n→ Email: tcebot@seu-dominio.com"
            }), 403
        
        except Exception as e:
            error_msg = str(e).lower()
            if "not found" in error_msg or "does not exist" in error_msg:
                print(f"[TESTE] ❌ ID INVÁLIDO: {e}")
                return jsonify({
                    "status": "erro",
                    "message": "❌ ID INVÁLIDO! Planilha não encontrada.\n→ Verifique se o ID está correto.\n→ Copie direto da URL do Google Sheets."
                }), 404
            else:
                print(f"[TESTE] ❌ ERRO: {e}")
                return jsonify({
                    "status": "erro",
                    "message": f"❌ ERRO ao conectar: {e}"
                }), 400
    
    except Exception as e:
        print(f"[TESTE] ❌ ERRO GERAL: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({
            "status": "erro",
            "message": f"Erro ao testar planilha: {str(e)}"
        }), 500


@app.route('/api/rodar-agora', methods=['POST'])
def rodar_agora():
    """Roda o bot imediatamente"""
    try:
        def run_bot():
            try:
                os.chdir(PROJECT_DIR)
                print(f"\n{'='*70}")
                print(f"[BOT] Iniciando execução do bot")
                print(f"[BOT] Diretório: {PROJECT_DIR}")
                print(f"[BOT] Python: {sys.executable}")
                
                print(f"[BOT] Importando main...")
                from main import main as bot_main
                
                print(f"[BOT] Carregando configuração...")
                config = load_config()
                print(f"[BOT] Datas: {config.get('datas', {})}")
                print(f"[BOT] Execução: {config.get('execucao', {})}")
                print(f"[BOT] Google Sheets: {config.get('google_sheets', {})}")
                
                print(f"[BOT] Executando bot_main()...")
                bot_main()
                
                print(f"[BOT] ✅ Bot finalizado com sucesso!")
                print(f"{'='*70}\n")
            except ImportError as e:
                print(f"\n[BOT] ❌ ERRO DE IMPORTAÇÃO: {e}")
                print(f"[BOT] Caminho de busca Python: {sys.path[:3]}")
                import traceback
                traceback.print_exc()
            except KeyboardInterrupt:
                print(f"\n[BOT] ⚠️  Bot interrompido pelo usuário")
            except Exception as e:
                print(f"\n[BOT] ❌ ERRO DURANTE EXECUÇÃO: {e}")
                import traceback
                traceback.print_exc()
        
        # Rodar em background com rastreamento do driver
        def run_bot_with_tracking():
            """Wrapper que rastreia o driver global"""
            global active_driver
            try:
                # Criar driver ANTES de chamar bot_main
                print("[BOT] Criando driver Chrome...")
                from browser.chrome import get_driver as get_chrome_driver
                active_driver = get_chrome_driver(headless=False)
                
                # Chamar bot_main normalmente (que usa get_driver novamente, mas ok)
                run_bot()
            except Exception as e:
                print(f"[BOT] ❌ ERRO: {e}")
            finally:
                # Limpar driver ao sair
                with driver_lock:
                    if active_driver:
                        try:
                            print("[BOT] Fechando Chrome...")
                            active_driver.quit()
                        except:
                            pass
                        active_driver = None
        
        thread = threading.Thread(target=run_bot_with_tracking, daemon=True)
        thread.start()
        
        return jsonify({"status": "ok", "message": "Bot iniciado! Acompanhe no Chrome e no console..."})
    
    except Exception as e:
        print(f"[API] ❌ ERRO ao iniciar rodar-agora: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({"status": "erro", "message": str(e)}), 400


@app.route('/api/teste', methods=['GET'])
def teste():
    """Endpoint simples para testar conexão"""
    return jsonify({"status": "ok", "message": "API respondendo corretamente"})


@app.route('/api/logs', methods=['GET'])
def get_logs():
    """Lista arquivos de log"""
    logs_dir = PROJECT_DIR / "logs"
    
    if not logs_dir.exists():
        return jsonify([])
    
    logs = sorted(logs_dir.glob("*.log"), reverse=True)[:10]  # Últimos 10
    return jsonify([{
        "nome": log.name,
        "data": log.stat().st_mtime
    } for log in logs])


@app.route('/api/log/<filename>', methods=['GET'])
def get_log_content(filename):
    """Retorna conteúdo do log"""
    log_file = PROJECT_DIR / "logs" / filename
    
    if not log_file.exists() or not str(log_file).startswith(str(PROJECT_DIR / "logs")):
        return jsonify({"erro": "Arquivo não encontrado"}), 404
    
    with open(log_file, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    
    return jsonify({"conteudo": content})


@app.route('/api/fechar-bot', methods=['POST'])
def fechar_bot():
    """Encerra o bot gracefully - fecha apenas a aba do scraper, não todo Chrome"""
    global active_driver
    
    print("\n[WEB] Encerrando bot...")
    print("[WEB] Fechando aba do scraper (mantendo Chrome e outras abas)...")
    
    # Fechar apenas a aba do bot (não o Chrome todo)
    with driver_lock:
        if active_driver:
            try:
                # Tentar fechar a aba/janela do extrato (close, não quit)
                print("[WEB] Fechando aba do bot...")
                active_driver.close()
                print("[WEB] ✅ Aba do scraper fechada!")
                print("[WEB] Chrome continua aberto com suas outras abas! 👍")
            except Exception as e:
                print(f"[WEB] ⚠️ Erro ao fechar aba: {e}")
                # Se fechar a aba falhar, tenta quit como fallback
                try:
                    active_driver.quit()
                    print("[WEB] Chrome encerrado (fallback)")
                except:
                    pass
            finally:
                active_driver = None
    
    print("[WEB] Até logo! 👋\n")
    
    # Retornar OK primeiro, depois encerrar Flask
    def shutdown():
        import time
        time.sleep(1)  # Aguardar 1 segundo antes de encerrar Flask
        import os
        import signal
        os.kill(os.getpid(), signal.SIGTERM)
    
    # Iniciar encerramento em thread separada
    threading.Thread(target=shutdown, daemon=True).start()
    
    return jsonify({"status": "ok", "message": "Bot encerrado"}), 200


if __name__ == '__main__':
    print("\n[WEB] Iniciando interface...")
    print("[OK] Acesse em: http://localhost:5000\n")
    
    app.run(debug=False, host='127.0.0.1', port=5000, use_reloader=False, threaded=True)
