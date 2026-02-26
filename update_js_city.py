#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# Atualizar o JavaScript de salvarConfigAsync para incluir cidade_especifica

with open('templates/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Encontrar e atualizar salvarConfigAsync
old_payload = """            const payload = {
                datas: {
                    mes_inicio: mesInicio,
                    mes_fim: mesFim
                },
                execucao: {
                    max_cidades: maxCidades,
                    fast_mode: fastMode
                },
                google_sheets: {
                    spreadsheet_id: spreadsheetId
                }
            };"""

new_payload = """            const cidadeEspecifica = document.getElementById('cidadeEspecifica').value.trim();
            
            const payload = {
                datas: {
                    mes_inicio: mesInicio,
                    mes_fim: mesFim
                },
                execucao: {
                    max_cidades: maxCidades,
                    fast_mode: fastMode,
                    cidade_especifica: cidadeEspecifica
                },
                google_sheets: {
                    spreadsheet_id: spreadsheetId
                }
            };"""

content = content.replace(old_payload, new_payload)

# Também atualizar carregarConfig para restaurar cidade_especifica
old_loaded_city = """                    if (data.execucao) {
                        const maxCidades = data.execucao.max_cidades;
                        const selectElement = document.getElementById('maxCidades');
                        
                        if (maxCidades === null) {
                            selectElement.value = 'null';
                        } else if ([10, 20, 50, 100].includes(maxCidades)) {
                            selectElement.value = maxCidades.toString();
                        } else {
                            selectElement.value = 'custom';
                            document.getElementById('customCidades').value = maxCidades;
                            toggleCustomCidades();
                        }
                        
                        document.getElementById('fastMode').checked = data.execucao.fast_mode !== false;
                    }"""

new_loaded_city = """                    if (data.execucao) {
                        const maxCidades = data.execucao.max_cidades;
                        const selectElement = document.getElementById('maxCidades');
                        
                        if (maxCidades === null) {
                            selectElement.value = 'null';
                        } else if ([10, 20, 50, 100].includes(maxCidades)) {
                            selectElement.value = maxCidades.toString();
                        } else {
                            selectElement.value = 'custom';
                            document.getElementById('customCidades').value = maxCidades;
                            toggleCustomCidades();
                        }
                        
                        document.getElementById('fastMode').checked = data.execucao.fast_mode !== false;
                        
                        if (data.execucao.cidade_especifica) {
                            document.getElementById('cidadeEspecifica').value = data.execucao.cidade_especifica;
                        }
                    }"""

content = content.replace(old_loaded_city, new_loaded_city)

with open('templates/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("[✓] JavaScript do index.html atualizado para salvar cidade_especifica!")
