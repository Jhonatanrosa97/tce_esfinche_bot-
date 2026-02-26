#!/usr/bin/env python
import os

paths_to_check = [
    r"C:\Program Files (x86)\Inno Setup 6",
    r"C:\Program Files\Inno Setup 6",
    r"C:\Program Files (x86)\Inno Setup 5",
    r"C:\Program Files\Inno Setup 5",
    r"C:\InnoSetup",
    r"C:\Users\jhonatan.oliveira\AppData\Local\Inno Setup",
]

print("Procurando Inno Setup...\n")

for path in paths_to_check:
    if os.path.exists(path):
        print(f"✅ Encontrado: {path}")
        # Listar arquivos nesse diretório
        try:
            files = os.listdir(path)
            for f in files[:10]:
                print(f"   - {f}")
        except:
            pass
    else:
        print(f"❌ Não encontrado: {path}")

# Procurar recursivamente em Program Files
print("\nProcurando ISCC.exe em Program Files...")
for root, dirs, files in os.walk(r"C:\Program Files"):
    if "ISCC.exe" in files:
        print(f"✅ ENCONTRADO: {os.path.join(root, 'ISCC.exe')}")
        break
    # Limitar profundidade
    if root.count(os.sep) - r"C:\Program Files".count(os.sep) > 3:
        del dirs[:]

print("\nProcurando em Program Files (x86)...")
for root, dirs, files in os.walk(r"C:\Program Files (x86)"):
    if "ISCC.exe" in files:
        print(f"✅ ENCONTRADO: {os.path.join(root, 'ISCC.exe')}")
        break
    # Limitar profundidade
    if root.count(os.sep) - r"C:\Program Files (x86)".count(os.sep) > 3:
        del dirs[:]
