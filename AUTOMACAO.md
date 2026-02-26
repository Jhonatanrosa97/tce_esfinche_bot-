# 🤖 Configuração Automática - Bot TCE E-Sfinge

## ✅ Arquivos Criados:

1. **config.json** - Configuração que o cliente edita
2. **rodar_bot.bat** - Script que roda o bot
3. **Este arquivo** - Instruções para automação

---

## 📋 ETAPA 1: Editar config.json

Abra `config.json` e customize:

```json
{
  "mes_inicio": "05/2025",    // Início do período
  "mes_fim": "12/2025",       // Fim do período
  "max_cidades": null,        // null = todas 295 | 50 = só 50 primeiras
  "fast_mode": true          // true = rápido | false = lento
}
```

**Exemplo:** Se o cliente quer só meses 09/2025 até 11/2025:
```json
"mes_inicio": "09/2025",
"mes_fim": "11/2025"
```

---

## ⏰ ETAPA 2: Configurar Task Scheduler (Windows)

O bot vai rodar AUTOMATICAMENTE toda **sexta-feira às 13h**.

### Opção A: Manual (fácil)

1. **Abra Task Scheduler:**
   - Pressione `WIN + R`
   - Digite: `taskschd.msc`
   - Pressione ENTER

2. **Clique em "Create Basic Task"** (painel direito)

3. **Preenchimento:**
   - **Name:** `Bot TCE E-Sfinge`
   - **Description:** `Atualiza status de cidades de SC automaticamente`

4. **Trigger (Disparador):**
   - Clique "Next"
   - Selecione: **"Weekly"** (Semanal)
   - **Recur every:** 1 week
   - **Dia:** Marque ✓ **Friday** (Sexta-feira)
   - **Time:** **13:00** (13h da tarde)
   - Clique "Next"

5. **Action (Ação):**
   - Selecione: **"Start a program"**
   - **Program/script:**
     ```
     C:\Users\jhonatan.oliveira\Documents\tce_esfinche_bot\rodar_bot.bat
     ```
   - Clique "Next"

6. **Finish:**
   - ✓ "Open the Properties dialog..."
   - Clique "Finish"

7. **Na aba "General":**
   - ✓ "Run whether user is logged in or not"
   - ✓ "Run with highest privileges"

8. **Clique "OK"**

---

### Opção B: Script PowerShell (automático)

Se quiser automatizar tudo via command:

```powershell
# Abra PowerShell como ADMINISTRADOR e execute:

$Action = New-ScheduledTaskAction -Execute "C:\Users\jhonatan.oliveira\Documents\tce_esfinche_bot\rodar_bot.bat"
$Trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Friday -At 13:00
$Setting = New-ScheduledTaskSettingsSet -RunOnlyIfNetworkAvailable -StartWhenAvailable
$Task = New-ScheduledTask -Action $Action -Trigger $Trigger -Settings $Setting -Description "Bot TCE E-Sfinge"
Register-ScheduledTask -TaskName "Bot TCE E-Sfinge" -InputObject $Task -Force -User "System"
```

---

## 📊 O Que Acontece:

**Toda sexta-feira às 13:00:**

1. Task Scheduler roda `rodar_bot.bat`
2. Bot abre Chrome automaticamente
3. Aguarda você fazer login (manual - 30 seg)
4. Coleta dados de todas 295 cidades (com períodos do config.json)
5. Atualiza planilha Google Sheets
6. Cria log em `logs/bot_run_YYYYMMDD_HHMM.log`
7. Fecha tudo sozinho

---

## 🔍 Verificar se está Funcionando:

**Ver logs:**
```
C:\Users\jhonatan.oliveira\Documents\tce_esfinche_bot\logs\
```

**Ver tarefas agendadas:**
```
taskschd.msc → Library → Procure por "Bot TCE"
```

**Testar manualmente antes:**
```
Clique direito em "Bot TCE E-Sfinge" → Run
```

---

## ⚠️ Notas Importantes:

- ✅ Computador deve estar **LIGADO** às 13h de sexta (ou deixar dormir ligado)
- ✅ Internet deve estar conectada
- ✅ Microsoft Edge/Chrome instalado (para login automático)
- ✅ Logs ficam em `logs/` para debugging

---

## 🚀 Próximas Versões:

[ ] Suportar seleção de meses via interface web
[ ] Notificação por email ao término
[ ] Dashboard para visualizar histórico
[ ] Parar execução se houver muitos erros

---

**Pronto para usar!** 🎉
