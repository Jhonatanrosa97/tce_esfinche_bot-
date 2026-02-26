#!/usr/bin/env python
import subprocess
import os
import sys

# Tenta encontrar ISCC.exe
iscc_paths = [
    r"C:\Program Files (x86)\Inno Setup 6\ISCC.exe",
    r"C:\Program Files\Inno Setup 6\ISCC.exe",
    r"C:\Program Files (x86)\Inno Setup 5\ISCC.exe",
]

iscc_exe = None
for path in iscc_paths:
    if os.path.exists(path):
        iscc_exe = path
        print(f"✅ Encontrado ISCC.exe: {path}")
        break

if not iscc_exe:
    print("❌ ISCC.exe não encontrado nos caminhos padrão")
    # Tentar procurar no PATH
    result = subprocess.run(["where", "iscc.exe"], capture_output=True, text=True)
    if result.stdout:
        iscc_exe = result.stdout.strip().split('\n')[0]
        print(f"✅ Encontrado no PATH: {iscc_exe}")
    else:
        print("❌ ISCC.exe não está no PATH!")
        sys.exit(1)

if iscc_exe:
    print(f"\nCompilando instalador com: {iscc_exe}")
    os.chdir(r"c:\Users\jhonatan.oliveira\Documents\tce_esfinche_bot")
    
    try:
        result = subprocess.run([iscc_exe, "BotTCE.iss"], capture_output=True, text=True, timeout=120)
        
        with open("build_output.txt", "w", encoding="utf-8") as f:
            f.write("=== STDOUT ===\n")
            f.write(result.stdout)
            f.write("\n\n=== STDERR ===\n")
            f.write(result.stderr)
            f.write(f"\n\n=== EXIT CODE: {result.returncode} ===\n")
        
        print("✅ Build output salvo em build_output.txt")
        print("\nÚltimas linhas da compilação:")
        lines = result.stdout.split('\n')
        for line in lines[-10:]:
            if line.strip():
                print(line)
        
        if result.returncode == 0:
            print("\n✅ INSTALADOR COMPILADO COM SUCESSO!")
        else:
            print(f"\n❌ Erro na compilação (código: {result.returncode})")
            
    except Exception as e:
        print(f"❌ Erro ao executar ISCC: {e}")
        sys.exit(1)
else:
    print("❌ Não conseguiu localizar ISCC.exe")
    sys.exit(1)
