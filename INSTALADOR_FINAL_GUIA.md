# Bot TCE E-Sfinge - Guia de Instalação Final

## Status Atual ✅

- [x] Código validado e atualizado
- [x] BotTCE.exe gerado (82 MB, pronto para uso)
- [x] Script INNO Setup criado (BotTCE.iss)
- [ ] BotTCE-Setup.exe compilado (PRÓXIMO PASSO)

---

## ⚡ PRÓXIMAS ETAPAS (15 minutos)

### PASSO 1: Instalar INNO Setup

**Opção A: Download Manual (Recomendado)**
1. Acesse: https://jrsoftware.org/isdl.php
2. Baixe: "Inno Setup 6 (Unicode)" 
3. Execute o instalador
4. Clique em "Next" várias vezes até completar
5. Aceite o padrão em tudo

**Opção B: Via Chocolatey (se tiver)**
```bash
choco install innosetup
```

---

### PASSO 2: Compilar o Instalador

Após instalar INNO Setup, execute:

```bash
# No terminal Git Bash, dentro da pasta do projeto:
cd c:\Users\jhonatan.oliveira\Documents\tce_esfinche_bot
./compile_setup.bat
```

**OU** clique 2x em `compile_setup.bat` diretamente

---

### PASSO 3: Verificar Resultado

Se tudo correr bem:
- ✅ Arquivo criado: `dist\BotTCE-Setup.exe` (~80-100 MB)
- ✅ Mensagem: "[OK] Instalador compilado com sucesso!"

---

## 📦 O QUE JÁ ESTÁ PRONTO

### BotTCE.exe
- **Localização**: `dist\BotTCE.exe`
- **Tamanho**: 82 MB
- **O que faz**: Inicia a interface web (Flask) e abre o navegador
- **Função**: Permite ao usuário configurar datas, modo rápido e planilha Google
- **Uso**: Clique 2x para iniciar

### BotTCE.iss (Script INNO Setup)
- **Localização**: `BotTCE.iss`
- **O que faz**: Define como o instalador vai funcionar
- **Inclui**:
  - BotTCE.exe
  - Arquivos de configuração (config.json)
  - Documentação (README, guias)
  - Scripts de suporte
  - Atalho na área de trabalho
  - Menu desinstalar

### compile_setup.bat (Automação)
- **Localização**: `compile_setup.bat`
- **O que faz**: Automatiza a compilação do instalador INNO
- **Verifica**: Se INNO Setup está instalado, se BotTCE.exe existe, etc

---

## 🎯 RESULTADO FINAL

Após compilar `BotTCE-Setup.exe`, usuários finais poderão:

1. **Fazer Download**: Receber arquivo `BotTCE-Setup.exe` (~80 MB)
2. **Instalar**: Clicar 2x e seguir o assistente (5 minutos)
3. **Usar**: Desktop terá atalho "Bot TCE E-Sfinge"
4. **Configurar**: Abrir interface web → editar datas, modo rápido, planilha
5. **Rodar**: Clicar em "Rodar Bot Agora" para iniciar coleta de dados

---

## 🔧 ESTRUTURA FINAL DO INSTALADOR

```
BotTCE-Setup.exe (80-100 MB)
   ├── BotTCE.exe (programa principal)
   ├── config.json (configuração - pode editar após instalar)
   ├── templates/ (HTML da interface)
   ├── sheets/ (Google Sheets client)
   ├── browser/ (Chrome driver)
   ├── tcebot-*.json (credenciais Google)
   ├── README.md
   ├── INTERFACE_GUIA.md
   ├── SETUP_GOOGLE_SHEETS.md
   └── Uninstall.exe (desinstalador)
```

---

## ⚙️ CONFIGURAÇÃO PÓS-INSTALAÇÃO

Após instalar no cliente, edite se necessário:

**Para mudar Google Sheets:**
- Via interface web: http://localhost:5000 → "Google Sheets" → ID da Planilha
- Ou edite manualmente: `C:\Program Files\Bot TCE E-Sfinge\config.json`

**Para mudar datas:**
- Via interface web: http://localhost:5000 → "Datas" → Mês Início / Mês Fim
- Ou edite manualmente: `config.json`

**Para modo rápido/normal:**
- Via interface web: Checkbox "Modo Rápido"
- Ou edite manualmente: `config.json` → "fast_mode": true/false

---

## ✅ CHECKLIST ANTES DE DISTRIBUIR

- [ ] BotTCE.exe funciona (duplo clique → interface abre)
- [ ] Interface web carrega em http://localhost:5000
- [ ] Pode carregar config.json
- [ ] Pode salvar novas configurações
- [ ] Google Sheets ID pode ser alterado
- [ ] BotTCE-Setup.exe foi compilado com sucesso
- [ ] Setup instala sem erros
- [ ] Atalho criado na área de trabalho
- [ ] Programa pode ser desintalado via Painel de Controle

---

## 📞 PRÓXIMAS AÇÕES

1. **Instale INNO Setup** (se não tiver)
2. **Execute compile_setup.bat**
3. **Teste BotTCE-Setup.exe** em uma VM ou máquina sem Python
4. **Distribua** para clientes finais

---

**Criado**: 2026-02-23  
**Status**: Pronto para compilação final  
**Próximo Step**: Instalar INNO Setup + executar compile_setup.bat
