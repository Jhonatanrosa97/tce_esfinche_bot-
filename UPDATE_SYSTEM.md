# 🔄 Sistema de Atualização Remota

## Por Que?

Depois de entregar o Bot para clientes, você pode querer:
- ✅ Corrigir bugs
- ✅ Adicionar novas features
- ✅ Melhorar performance
- ✅ Sem o cliente baixar tudo novamente

**Solução:** Sistema de auto-update que baixa mudanças automaticamente!

---

## 🏗️ Como Funciona

### Arquitetura

```
SEU SERVIDOR (você hospeda)
    └─ update_server.py (HTTP server)
        ├─ /version.json (qual é a versão nova)
        └─ /builds/ (arquivos ZIP com código novo)

CLIENTE (usa bot)
    └─ launcher.py (checa version.json)
        └─ Se houver update, baixa builds/bot_vX.X.X.zip
           └─ Extrai e sobrescreve arquivos
           └─ Mantém config.json intacto
```

### Fluxo de Update

```
VERSÃO 1.0.0 → VERSÃO 1.0.1

Cliente abre Bot (launcher.py)
    ↓
Checa URL do servidor: /version.json
    ↓
Compara: 1.0.0 (local) vs 1.0.1 (servidor)
    ↓
❌ Diferente? Baixa: /builds/bot_v1.0.1.zip
    ↓
Extrai para pasta temporária
    ↓
Sobrescreve: main.py, interface.py, etc
    ↓
Mantém: config.json (dados do cliente intactos!)
    ↓
Salva nova versão: version.json = 1.0.1
    ↓
Inicia bot normalizado
```

---

## 🚀 Como Configurar

### PASSO 1: Criar Servidor de Updates

#### Opção A: Local (para teste)

1. Crie uma pasta em seu PC:
   ```
   C:\bot_updates_server\
   ```

2. Copie estes arquivos:
   ```
   C:\bot_updates_server\
   ├── update_server.py  (você já tem - copie do projeto)
   ├── version.json      (você já tem - copie)
   └── builds/
       └── bot_v1.0.0.zip (você criará)
   ```

3. No `launcher.py` do cliente, mude:
   ```python
   UPDATE_SERVER = "http://SEU_IP:8888/bot/"
   ```

4. Inicie o servidor:
   ```
   python C:\bot_updates_server\update_server.py
   ```

5. Teste:
   - Cliente tenta se conectar em `http://SEU_IP:8888/bot/version.json`
   - Deve retornar JSON com versão

#### Opção B: Hosting Online (Recomendado para produção)

Use qualquer servidor web (Apache, Nginx, Python direto):

```
https://seu-dominio.com/bot/
├── version.json
└── builds/
    ├── bot_v1.0.0.zip
    ├── bot_v1.0.1.zip
    └── ...
```

No `launcher.py`:
```python
UPDATE_SERVER = "https://seu-dominio.com/bot/"
```

---

### PASSO 2: Criar Arquivo de Versão

**`version.json`:**
```json
{
  "version": "1.0.1",
  "release_date": "2026-02-25",
  "changelog": "Corrigido bug de seleção de cidades"
}
```

---

### PASSO 3: Criar Build ZIP

Quando mudar seu código:

1. Faça as modificações em sua cópia local
2. Teste tudo (rode 10 cidades, vê se funciona)
3. Incremente a versão no arquivo `version.json`:
   ```
   1.0.0 → 1.0.1 (patch)
   1.0.x → 1.1.0 (minor)
   1.x.x → 2.0.0 (major)
   ```

4. Crie um ZIP com APENAS os arquivos mudados:
   ```
   bot_v1.0.1.zip
   ├── main.py
   ├── interface.py
   ├── esfinge_extrato.py
   ├── sheets/
   │   └── google_sheets.py
   └── templates/
       └── index.html
   ```

   **⚠️ NÃO inclua:**
   - config.json
   - tcebot-... .json (credenciais)
   - logs/
   - screenshots/

5. Hospede em seu servidor:
   ```
   https://seu-servidor.com/bot/builds/bot_v1.0.1.zip
   ```

6. Atualize `version.json`:
   ```
   "version": "1.0.1"
   ```

---

## ✅ Exemplo Completo

### Cenário: Encontrar Bug + Distribuir Fix

**DIA 1: Descobriu Bug**
```
Clientes reportam: "Não acha cidade X"
Você analisa → Checa esfinge_extrato.py → Encontra problema
Corrige o código
Testa com 10 cidades → Funciona!
```

**DIA 2: Distribuir Fix**

1. Atualize `version.json`:
   ```json
   {
     "version": "1.0.1",
     "changelog": "Corrigido: Busca de cidades com acentos"
   }
   ```

2. Crie `bot_v1.0.1.zip`:
   ```
   7-Zip (direito do mouse) → Adicionar ao arquivo
   Selecione apenas: esfinge_extrato.py
   ```

3. Hospede em seu servidor:
   ```
   /builds/bot_v1.0.1.zip
   ```

4. **Clientes automaticamente receberão update!**
   - Próxima vez que abrir: Download + Install automático
   - config.json mantido (não muda datas/configuração)
   - Tudo transparente!

---

## 🔐 Segurança

### Validações no launcher.py

```python
# Só aceita versões se tiverem formato correto (1.0.0)
remote_version = parse_version(response)

# Timeout de 5 segundos (não trava esperando)
urllib.request.urlopen(url, timeout=5)

# Se servidor offline, ignora e roda versão local
except Exception:
    log("Servidor indisponível, rodando versão local")
```

### Recomendações

- ✅ Use HTTPS (não HTTP)
- ✅ Versione todos os ZIPs (`bot_v1.0.0.zip`, `bot_v1.0.1.zip`)
- ✅ Mantenha backup de versões antigas
- ✅ Teste ZIP antes de hospedar (extraia e rode)
- ✅ Documente changelog (o que mudou)

---

## 📊 Estrutura de Versão

Use [Semantic Versioning](https://semver.org/):

```
MAJOR.MINOR.PATCH

1.0.0  → Versão inicial
1.0.1  → Bugfix (correção pequena)
1.1.0  → Novo feature (compatível com 1.0.x)
2.0.0  → Breaking change (incompatível com 1.x)
```

Exemplos:
- `1.0.0` → Release inicial
- `1.0.1` → Corrige bug de search
- `1.1.0` → Adiciona modo dark na interface
- `2.0.0` → Muda banco de dados (incompatível)

---

## 🛠️ Troubleshooting

### "Cliente não baixa update"

**Causas:**
1. ❌ `UPDATE_SERVER` no launcher.py aponta para URL errada
2. ❌ Servidor offline
3. ❌ Arquivo ZIP corrompido

**Solução:**
- Teste manualmente: `http://seu-servidor.com/bot/version.json`
- Verifique ZIP com `7-Zip` ou `WinRAR`

### "Update baixa, mas não instala"

**Causa:**
- Arquivo em uso (cliente rodando bot)
- Permissões insuficientes

**Solução:**
- Feche bot completamente antes de update
- Rode como administrador

### "Atualizou, mas config.json desapareceu"

**Isso NÃO deve acontecer!** O código:
```python
# Estes arquivos NÃO são sobrescritos:
skip_files = ['config.json', 'tcebot-*.json', 'logs/', 'screenshots/']
```

Se perdeu, está em `logs/` com backup automático.

---

## 📞 Monitoramento

Adicione logging no servidor:

```python
# update_server.py
print(f"[{datetime.now()}] Download: bot_v1.0.0.zip por {client_ip}")
print(f"[{datetime.now()}] Check version.json por {client_ip}")
```

Assim você vê:
- Quantos clientes checam updates
- Qual versão cada um usa
- Se alguém fica "preso" em versão antiga

---

## 🎯 Recomendação Final

**Para começar simples:**

1. Use local (em seu PC)
   ```
   python C:\bot_updates_server\update_server.py
   ```

2. Teste com 1 cliente (amigo)
   ```
   launcher.py → checa seu IP:8888
   ```

3. Se funcionar, hospede em servidor real
   ```
   https://seu-dominio.com/bot/
   ```

4. Todas futuras atualizações são automáticas!

---

**Criado em:** 2026-02-23
**Status:** ✅ Pronto para usar
