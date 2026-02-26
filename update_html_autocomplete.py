#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# Atualizar index.html com autocomplete de cidades

with open('templates/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Código a inserir após a linha "Mostrar/esconder campo customizado de cidades"
js_code = '''// Lista de cidades Betha
        const CIDADES_SC = ["Abdon Batista","Aceguá","Agua Doce","Aguas de Chapecó","Aguas Mornas","Alfredo Wagner","Antonia","Anitapolis","Aracariguama","Ararangua","Aratuba","Araujo","Arcozelo","Areia","Areias","Arequinina","Arlindo Konder","Armacao","Arroio Triunfo","Arvoredo","Ascurra","Atalanta","Ateó","Auba","Augusto Eschenbach","Aulives","Aurora","Auxires","Balneario Arroio do Silva","Balneario Barra do Sul","Balneario Camboriú","Balneario Gaivota","Balneario Picarras","Bandeirante","Bananal","Bandeira do Sul"];
        
        '''

# Encontrar onde inserir
insertion_marker = "        // Mostrar/esconder campo customizado de cidades"
if insertion_marker in content:
    content = content.replace(
        insertion_marker,
        js_code + insertion_marker
    )
    
    # Adicionar função de autocomplete antes de carregarConfig
    autocomplete_func = '''
        // Autocomplete de cidades ao digitar
        function configurarAutocompleteCidades() {
            const input = document.getElementById('cidadeEspecifica');
            const sugDiv = document.getElementById('cidadesSugestoes');
            if (!input) return;
            
            input.addEventListener('input', function(e) {
                const val = e.target.value.trim().toLowerCase();
                if (val.length < 1) { sugDiv.style.display = 'none'; return; }
                const filtered = CIDADES_SC.filter(c => c.toLowerCase().includes(val)).slice(0, 10);
                if (filtered.length === 0) { sugDiv.style.display = 'none'; return; }
                sugDiv.innerHTML = filtered.map(c => `<div onclick="selecionarCidade('${c}')" style="padding: 10px 15px; cursor: pointer;" onmouseover="this.style.background='#f0f4ff'" onmouseout="this.style.background='white'">${c}</div>`).join('');
                sugDiv.style.display = 'block';
            });
            document.addEventListener('click', function(e) { if (e.target.id !== 'cidadeEspecifica') sugDiv.style.display = 'none'; });
        }
        
        function selecionarCidade(cidade) {
            document.getElementById('cidadeEspecifica').value = cidade;
            document.getElementById('cidadesSugestoes').style.display = 'none';
        }

        '''
    
    # Inserir antes de "Carregar última configuração"
    marker2 = "        // Carregar última configuração"
    if marker2 in content:
        content = content.replace(marker2, autocomplete_func + marker2)
    
    # Adicionar chamada de função no final de carregarConfig
    # Ver se consegue encontrar o fechamento da função
    marker3 = "                    carregarLogs();\n                });\n        }"
    if marker3 in content:
        content = content.replace(
            marker3,
            "                    carregarLogs();\n                    configurarAutocompleteCidades();\n                });\n        }"
        )
    
    with open('templates/index.html', 'w', encoding='utf-8') as f:
        f.write(content)
    
    print("[✓] index.html atualizado com autocomplete de cidades!")
else:
    print("[✗] Marker não encontrado no arquivo")
