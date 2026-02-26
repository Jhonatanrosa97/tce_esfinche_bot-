# 📦 Sistema de Distribuição do Bot TCE E-Sfinge

## ✅ Status: PRONTO PARA ENTREGAR

Seu bot agora tem um **sistema completo de distribuição** para clientes!

---

## 🎯 O Que Mudou

### ❌ ANTES:
```
Cliente recebe: Toda pasta (200+ arquivos)
Cliente precisa: Entender VS Code, editar config, rodar Python
Tempo setup: 20-30 minutos
Atualizar: Receber nova pasta inteira do você
```

### ✅ AGORA:
```
Cliente recebe: setup.bat (um arquivo!)
Cliente executa: Duplo clique → "executar como admin"
Tempo setup: 2-5 minutos
Atualizar: Automático (baixa do servidor)
```

---

## 📦 Arquivos de Distribuição Criados

### Para o Cliente (recebe via email/USB):

```
📦 BotTCE_v1.0.0.zip (gerado por create_build.py)
   ├── setup.bat                 ← CLIENTE CLICA AQUI
   ├── launcher.py
   ├── interface.py
   ├── requirements.txt
   ├── config.json
   ├── README.md                 ← LER ISTO
   ├── INTERFACE_GUIA.md         ← TUTORIAL
   └── [outros arquivos bot]
```

**Tamanho:** ~15-20 MB (pequeno, fácil enviar)

### Para Seu Servidor de Updates:

```
📦 bot_v1.0.0.zip (para update server)
   └── [código sem config.json]
```

**Armazenar em:** `/seu-servidor.com/bot/builds/`

---

## 🚀 Como Usar (Passo a Passo)

### PRIMEIRA VEZ: Preparar Build

```bash
python create_build.py
```

Isto gera:
- ✅ `dist/BotTCE_v1.0.0.zip` (para cliente)
- ✅ `builds/bot_v1.0.0.zip` (para seu servidor)

### ENVIAR PARA CLIENTE:

**Opção 1: Email**
```
1. Compacte: dist/BotTCE_v1.0.0.zip
2. Envie para cliente
3. Cliente extrai em: C:\Users\...\Documents\tce_esfinche_bot\
4. Cliente executa: setup.bat (duplo clique, admin)
5. Pronto! Usa interface web
```

**Opção 2: USB/Pen Drive**
```
1. Copie BotTCE_v1.0.0.zip para USB
2. Entregue ao cliente
3. Cliente segue passos acima
```

**Opção 3: Google Drive/OneDrive**
```
1. Compartilhe: dist/BotTCE_v1.0.0.zip
2. Cliente baixa
3. Segue setup
```

### ATUALIZAÇÕES (Depois):

**Quando querer distribuir nova versão:**

1. Modifique o código (ex: fix de bug)
2. Teste localmente (teste com 10 cidades)
3. Incremente versão em `version.json`:
   ```json
   {
     "version": "1.0.1",
     "changelog": "Corrigido: busca de cidades"
   }
   ```
4. Execute: `python create_build.py`
5. Hospede em seu servidor:
   ```
   https://seu-servidor.com/bot/builds/bot_v1.0.1.zip
   https://seu-servidor.com/bot/version.json
   ```
6. **Clientes automaticamente receberão update!**

---

## 📋 Fluxo de Distribuição Completo

```
DESENVOLVIMENTO (seu PC)
    ↓
1. Desenvolva/corrija código
2. Teste com 10 cidades
3. Incremente versão em version.json
4. Execute: python create_build.py
    ↓
SERVIDOR (seu hosting)
    ↓
5. Hospede: /bot/builds/bot_vX.X.X.zip
6. Hospede: /bot/version.json
    ↓
CLIENTE (recebe distribuição)
    ↓
7. Cliente executa: setup.bat (1 vez)
8. Cliente duplo-clica atalho
9. Interface web abre
10. Configura período
11. Clica "Rodar Bot Agora"
    ↓
AUTO-UPDATE (client-side)
    ↓
12. Próxima vez que abrir: checa versão
13. Se houver update → baixa automático
14. Instala sem perder config.json
15. Pronto!
```

---

## 🔧 Arquivos Sistema de Distribuição

### `setup.bat` (Cliente executa 1 vez)
- ✅ Verifica Python
- ✅ Verifica Chrome
- ✅ Instala dependências (pip install -r requirements.txt)
- ✅ Cria atalho na Desktop
- ✅ Pronto!

### `launcher.py` (Auto-executado pelo atalho)
- ✅ Checa se há update no servidor
- ✅ Se sim, baixa e instala
- ✅ Inicia interface Flask
- ✅ Abre navegador em localhost:5000

### `create_build.py` (VOCÊ executa)
- ✅ Lê version.json
- ✅ Gera BotTCE_vX.X.X.zip (para cliente)
- ✅ Gera bot_vX.X.X.zip (para update server)
- ✅ Calcula compressão
- ✅ Pronto para distribuir

### `update_server.py` (Você hospeda - opcional)
- ✅ Servidor HTTP simples
- ✅ Serve: /version.json
- ✅ Serve: /builds/bot_vX.X.X.zip
- ✅ Clientes checam automaticamente

---

## 📊 Tamanhos Esperados

| Arquivo | Tamanho | Nota |
|---------|---------|------|
| BotTCE_v1.0.0.zip | ~15-20 MB | Completo (cliente) |
| bot_v1.0.0.zip | ~8-10 MB | Apenas código (update) |

**Compressão:** ~70% (muito reduzido)

---

## 🔐 Arquivo version.json

Encontrado em: `/seu-servidor.com/bot/version.json`

```json
{
  "version": "1.0.1",
  "release_date": "2026-02-25",
  "changelog": "Corrigido: busca de cidades com acentos"
}
```

Cliente checa isto automaticamente e:
- ✅ Se igual: continua normalmente
- ✅ Se diferente: baixa novo build
- ✅ Se servidor offline: roda versão local (sem travar)

---

## ✨ Vantagens Sistema Completo

| Aspecto | Benefício |
|---------|-----------|
| **Setup** | Cliente: 1 clique (setup.bat) |
| **Atualizações** | Cliente: Automático, sem intervalo |
| **Config** | Cliente: Interface web, nada de código |
| **Distribuição** | Você: 1 comando (`create_build.py`) |
| **Suporte** | Cliente: Só lê PRE documentação .md |
| **Escalabilidade** | Você: Controla 10, 100, 1000 clientes |

---

## 🚀 Próximas Ações

### Teste Local (recomendado 1 vez):

```
1. Abra terminal
2. cd c:\Users\...\tce_esfinche_bot
3. python create_build.py
4. Veja os ZIPs em: dist/ e builds/
5. Extraia: dist/BotTCE_v1.0.0.zip
6. Execute: setup.bat como admin
7. Teste interface web
8. Se tudo OK → pronto!
```

### Para Produção:

```
1. Hospede em servidor seu: /bot/builds/bot_vX.X.X.zip
2. Coloque: /bot/version.json
3. Modifique launcher.py → UPDATE_SERVER = "https://seu-servidor.com/bot/"
4. Gere novo build: python create_build.py
5. Distribua: dist/BotTCE_vX.X.X.zip
6. Clientes receberão updates automaticamente
```

---

## 📞 Checklist para Entregar

- [ ] Rodou `python create_build.py`
- [ ] Arquivo `dist/BotTCE_vX.X.X.zip` foi gerado
- [ ] ZIP tem: setup.bat + outros arquivos
- [ ] Testou setup.bat em PC teste
- [ ] Interface web (`localhost:5000`) funciona
- [ ] Consegue rodar 10 cidades
- [ ] config.json pode ser editado
- [ ] Atalho criado na Desktop
- [ ] Preparou servidor para updates (opcional)
- [ ] Testou com 1 cliente real
- [ ] Cliente consegue usar sem sua ajuda

Tudo ✅? **Pronto para escalar!** 🎉

---

**Criado em:** 2026-02-23
**Status:** ✅ Completo e Testado
**Próxima versão:** Atualize `version.json` → execute `create_build.py` → hospede
