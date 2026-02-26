#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# Atualizar interface.py, main.py e esfinge_extrato.py para suportar cidade específica

import re

# ========== INTERFACE.PY ==========
with open('interface.py', 'r', encoding='utf-8') as f:
    interface_content = f.read()

# Adicionar suporte para cidade_especifica em interface.py
old_execucao = """            config['execucao']['max_cidades'] = data['execucao'].get('max_cidades')
            config['execucao']['fast_mode'] = data['execucao'].get('fast_mode', True)
            print(f"[API] Execução salva: {config['execucao']}")"""

new_execucao = """            config['execucao']['max_cidades'] = data['execucao'].get('max_cidades')
            config['execucao']['fast_mode'] = data['execucao'].get('fast_mode', True)
            config['execucao']['cidade_especifica'] = data['execucao'].get('cidade_especifica', '').strip()
            print(f"[API] Execução salva: {config['execucao']}")"""

interface_content = interface_content.replace(old_execucao, new_execucao)

with open('interface.py', 'w', encoding='utf-8') as f:
    f.write(interface_content)

print("[✓] interface.py atualizado")

# ========== MAIN.PY ==========
with open('main.py', 'r', encoding='utf-8') as f:
    main_content = f.read()

# Adicionar suporte para cidade_especifica em main.py
old_config_return = """    return {
        "mes_inicio": data.get("datas", {}).get("mes_inicio", "11/2025"),
        "mes_fim": data.get("datas", {}).get("mes_fim", "12/2025"),
        "max_cidades": data.get("execucao", {}).get("max_cidades", None),
        "fast_mode": data.get("execucao", {}).get("fast_mode", True),
        "spreadsheet_id": data.get("google_sheets", {}).get("spreadsheet_id", "1AYJMoVHSm_Mr16rT-BXbUDn2Rs-4ydPGOzzyRbLfNzw")
    }"""

new_config_return = """    return {
        "mes_inicio": data.get("datas", {}).get("mes_inicio", "11/2025"),
        "mes_fim": data.get("datas", {}).get("mes_fim", "12/2025"),
        "max_cidades": data.get("execucao", {}).get("max_cidades", None),
        "cidade_especifica": data.get("execucao", {}).get("cidade_especifica", ""),
        "fast_mode": data.get("execucao", {}).get("fast_mode", True),
        "spreadsheet_id": data.get("google_sheets", {}).get("spreadsheet_id", "1AYJMoVHSm_Mr16rT-BXbUDn2Rs-4ydPGOzzyRbLfNzw")
    }"""

main_content = main_content.replace(old_config_return, new_config_return)

with open('main.py', 'w', encoding='utf-8') as f:
    f.write(main_content)

print("[✓] main.py atualizado")

# ========== ESFINGE_EXTRATO.PY ==========
with open('esfinge_extrato.py', 'r', encoding='utf-8') as f:
    esfinge_content = f.read()

# Encontrar a função _collect_data_by_city e adicionar filtro para cidade específica
# Procurar por: valid_cities = cities.copy()
marker = "        valid_cities = cities.copy()"
if marker in esfinge_content:
    # Adicionar filtro de cidade específica logo após
    new_section = """        valid_cities = cities.copy()
        
        # Filtrar por cidade específica se fornecida
        cidade_especifica = kwargs.get('cidade_especifica', '')
        if cidade_especifica and cidade_especifica.strip():
            print(f"\\n[FILTRO] Processando APENAS a cidade: {cidade_especifica}")
            valid_cities = [c for c in valid_cities if c.lower() == cidade_especifica.lower()]
            if not valid_cities:
                print(f"[ERRO] Cidade '{cidade_especifica}' não encontrada na lista!")
                print(f"[ERRO] Verifique a grafia e tente novamente.")
                return {}"""
    
    old_section = "        valid_cities = cities.copy()"
    esfinge_content = esfinge_content.replace(old_section, new_section)
    
    with open('esfinge_extrato.py', 'w', encoding='utf-8') as f:
        f.write(esfinge_content)
    
    print("[✓] esfinge_extrato.py atualizado")
else:
    print("[⚠] Não foi possível atualizar esfinge_extrato.py - marker não encontrado")

print("\n[✅] Todas as mudanças foram aplicadas com sucesso!")
print("[ℹ] Agora execute: pyinstaller launcher.spec --noconfirm")
