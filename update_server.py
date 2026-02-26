"""
Servidor HTTP para servir atualizações do Bot TCE E-Sfinge
Coloque na pasta: /bot_updates_server/

Estrutura esperada:
/bot_updates_server/
  ├── update_server.py (este arquivo)
  ├── version.json (versão disponível)
  └── builds/
      ├── bot_v1.0.0.zip
      ├── bot_v1.0.1.zip
      └── ...
"""

import os
import json
from pathlib import Path
from http.server import HTTPServer, SimpleHTTPRequestHandler


class UpdateHandler(SimpleHTTPRequestHandler):
    """Handler personalizado para servir atualizações"""
    
    def do_GET(self):
        """Lida com requisições GET"""
        
        # Caminho do arquivo solicitado
        path = self.path.lstrip('/')
        
        # Servir version.json
        if path == 'version.json':
            version_file = Path(__file__).parent / 'version.json'
            
            if version_file.exists():
                with open(version_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                self.send_response(200)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(content.encode())
                return
            else:
                self.send_error(404, "version.json não encontrado")
                return
        
        # Servir arquivos de build
        if path.startswith('builds/'):
            file_path = Path(__file__).parent / path
            
            if file_path.exists() and file_path.is_file():
                with open(file_path, 'rb') as f:
                    content = f.read()
                
                self.send_response(200)
                self.send_header('Content-Type', 'application/zip')
                self.send_header('Content-Length', len(content))
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(content)
                return
            else:
                self.send_error(404, "Arquivo não encontrado")
                return
        
        # Arquivo não encontrado
        self.send_error(404, "Caminho inválido")
    
    def log_message(self, format, *args):
        """Personaliza logs"""
        print(f"[HTTP] {format % args}")


def main():
    """Inicia o servidor"""
    
    SERVER_HOST = '0.0.0.0'  # Aceita conexões de qualquer IP
    SERVER_PORT = 8888
    
    server_address = (SERVER_HOST, SERVER_PORT)
    httpd = HTTPServer(server_address, UpdateHandler)
    
    print("\n" + "="*60)
    print("  🌐 Servidor de Atualizações - Bot TCE E-Sfinge")
    print("="*60)
    print(f"\n✅ Servidor iniciado em: http://0.0.0.0:{SERVER_PORT}")
    print(f"📍 Acesso remoto: http://SEU_IP:{SERVER_PORT}")
    print(f"\n📁 Estrutura esperada:")
    print(f"   /bot_updates_server/")
    print(f"   ├── version.json")
    print(f"   └── builds/")
    print(f"       ├── bot_v1.0.0.zip")
    print(f"       ├── bot_v1.0.1.zip")
    print(f"       └── ...\n")
    
    # Verifica estrutura
    version_file = Path(__file__).parent / 'version.json'
    builds_dir = Path(__file__).parent / 'builds'
    
    if not version_file.exists():
        print("⚠️  version.json não encontrado!")
    if not builds_dir.exists():
        print("⚠️  Pasta 'builds/' não encontrada!")
    
    print("\nPressione Ctrl+C para encerrar\n")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n\n❌ Servidor encerrado")
        httpd.shutdown()


if __name__ == '__main__':
    main()
