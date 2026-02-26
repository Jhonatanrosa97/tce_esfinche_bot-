# 🤖 Bot TCE E-Sfinge - Versão Distribuição

## ⚡ INÍCIO RÁPIDO (1 minuto)

### Pré-requisitos:
- ✅ Windows 7 ou superior
- ✅ **Python** (instale se não tiver)
  - Acesse: https://www.python.org/downloads/
  - Baixe versão 3.8+
  - **Marque:** "Add Python to PATH" na instalação
- ✅ **Chrome** (se não tiver, instale de: https://www.google.com/chrome/)

### Instalação:

**1. Clique com direito em `setup.bat`**

![image placeholder]

**2. Selecione "Executar como administrador"**

![image placeholder]

**3. Aguarde... (2-3 minutos)**
- Verifica Python
- Instala dependências
- Cria atalho na Desktop

**4. Pronto! ✅**

---

## 🚀 Usando o Bot

### Primeira vez:

1. **Duplo clique no atalho** `Bot TCE E-Sfinge` (Desktop)
   
2. **Seu navegador abre** em `http://localhost:5000`

3. **Configure o período:**
   - Mês Inicial: `05/2025`
   - Mês Final: `12/2025`
   - Modo Rápido: ✅ (ativado)

4. **Clique "Salvar Configuração"**

5. **Clique "Rodar Bot Agora"**
   - Chrome abre sozinho
   - Bot começa a processar
   - Deixe rodando (3-6 horas)

### Outras vezes:

Simplesmente:
```
Duplo clique no atalho → Mude datas → "Rodar Bot Agora"
```

---

## 📁 Estrutura

```
Seu Downloads ou Documentos/
└── tce_esfinche_bot/
    ├── setup.bat              ← EXECUTE ISTO (1x)
    ├── launcher.py            ← Usado pelo setup
    ├── interface.py           ← Interface web
    ├── main.py                ← Bot principal
    ├── config.json            ← Sua configuração
    ├── requirements.txt        ← Dependências Python
    │
    ├─ 📖 INTERFACE_GUIA.md    ← LER PRIMEIRO!
    ├─ 📖 SETUP.md             ← Troubleshooting
    └─ 📖 UPDATE_SYSTEM.md     ← Atualizações automáticas
```

---

## ❓ Dúvidas Frequentes

### "Como funciona o setup.bat?"

```
setup.bat verifica:
1. ✅ Python instalado
2. ✅ Chrome disponível
3. ✅ Instala pacotes Python (selenium, flask, gspread, etc)
4. ✅ Cria atalho na Desktop
5. ✅ Pronto!
```

### "Preciso executar setup novamente?"

**NÃO!** Uma única vez.

Depois é só:
- Duplo clique no atalho
- Ou execute: `python launcher.py`

### "Pode enviar para outras pessoas?"

**SIM!** Copie toda a pasta `tce_esfinche_bot/` para outra pessoa.

Ela roda:
```
1. setup.bat (1x)
2. Bot já funciona
```

### "Como atualizar o bot?"

Automático! Se houver atualizações no servidor:
- Próxima vez que abrir, baixa sozinho
- Vê documentação: `UPDATE_SYSTEM.md`

### "O bot ficou lento"

Vá em `http://localhost:5000`:
- Ative "Modo Rápido" (⚡)
- Salve
- Rode denovo

Fica 3-6x mais rápido!

### "Bot não abre, erro no Python"

1. Verificação:
   ```
   Abra PowerShell/CMD:
   python --version
   ```
   Deve mostrar versão (ex: Python 3.10.5)

2. Se não mostrar → Python não está no PATH:
   ```
   Reinstale Python
   MARQUE: "Add Python to PATH"
   ```

3. Se ainda não funcionar:
   ```
   Clique Setup.bat novamente
   ```

---

## 🔄 Ciclo de Uso

```
Semana 1:
  Seg → Instala (setup.bat, 5 min)
  Ter → Configura datas (30 seg)
  Ter-noite → Roda bot (deixa overnight)
  Qua-manha → Dados em Google Sheets ✅

Semana 2 em diante:
  Toda sexta 13:00 → task scheduler roda automático
  OU manual: duplo clique no atalho
```

---

## 🔐 Segurança

- ✅ Credenciais Google: arquivo `.json` (protegido localmente)
- ✅ Config.json: permissão de escrita (seu PC)
- ✅ Updates: apenas de servidor confiável (SSL/HTTPS)
- ✅ Nunca coloca senha em config.json

---

## 📊 Estimativa de Tempo

```
Atividade              Tempo
─────────────────────────────
Instalação (setup.bat) 2-5 min
Configurar datas       30 seg
Rodar 10 cidades       20 min
Rodar todas 295        3-6 horas
```

---

## 📞 Suporte

### Problemas comuns:

| Problema | Solução |
|----------|---------|
| Python não encontrado | Reinstale Python (marque Add to PATH) |
| Chrome não abre | Instale Chrome manualmente |
| Porta 5000 em uso | Reinicie PC ou feche outras janelas |
| Dependências faltam | Rode setup.bat novamente |
| Google Sheets não atualiza | Verifique credenciais (.json) |

### Arquivo de Log

Cada execução do bot é registrada em:
```
logs/bot_run_YYYYMMDD_HHMM.log
```

Com status completo das cidades processadas.

---

## ✅ Checklist Inicial

- [ ] Python 3.8+ instalado (com PATH)
- [ ] Chrome instalado
- [ ] Executou `setup.bat` como admin
- [ ] Duplo clicou no atalho (Desktop)
- [ ] Interface web abriu (`localhost:5000`)
- [ ] Configurou meses
- [ ] Testou com 10 cidades
- [ ] Leu `INTERFACE_GUIA.md`

Tudo ✅? **PRONTO! Use livremente!** 🎉

---

**Última atualização:** 2026-02-23
**Suporte:** Veja documentação incluída (.md files)
