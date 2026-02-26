"""
Bot TCE E-Sfinge v1.0.0 - Launcher

Iniciador da interface web (Flask)
Abre automaticamente em http://localhost:5000

Desenvolvido por: Jhonatan Rosa
Email comercial: Jhonatan.oliveira@betha.com.br
Email pessoal: Jhonatan_btm@hotmail.com

Propriedade intelectual reservada © 2026
"""

import os
import sys
import webbrowser
import time
from pathlib import Path

# Muda para diretório do script
os.chdir(Path(__file__).parent)

# Adiciona pasta atual ao path
sys.path.insert(0, str(Path(__file__).parent))

print("\n" + "="*70)
print("  ╔════════════════════════════════════════════════════════════╗")
print("  ║   BOT TCE E-SFINGE v1.0.0                                  ║")
print("  ║   Automatizador de Coleta de Dados - Prefeituras           ║")
print("  ║                                                            ║")
print("  ║   Desenvolvido por: Jhonatan Rosa                         ║")
print("  ║   Email: Jhonatan.oliveira@betha.com.br                   ║")
print("  ║   Suporte: Jhonatan_btm@hotmail.com                       ║")
print("  ╚════════════════════════════════════════════════════════════╝")
print("="*70 + "\n")

print("[1/3] Carregando Flask...")

from interface import app

print("[2/3] Iniciando servidor na porta 5000...")
time.sleep(1)

print("[3/3] Abrindo navegador...\n")

# Abre navegador UMA VEZ
try:
    webbrowser.open('http://localhost:5000', new=1, autoraise=True)
    print("[OK] Navegador aberto")
except Exception as e:
    print(f"[AVISO] Erro ao abrir navegador, abra manualmente: http://localhost:5000")

print("\n" + "="*60)
print("[OK] Interface disponivel em: http://localhost:5000")
print("="*60)
print("\nPressione Ctrl+C para encerrar\n")

# Executa Flask
try:
    app.run(debug=False, host='127.0.0.1', port=5000, use_reloader=False, threaded=True)
except KeyboardInterrupt:
    print("\n[OK] Servidor encerrado")
    sys.exit(0)

