# 🌐 Interface Web do Bot TCE E-Sfinge

## Como Usar (Super fácil!)

### 1️⃣ Iniciar a Interface

**Opção A:** Simplesmente abra o arquivo:
```
📁 iniciar_interface.bat
```

**Opção B:** Pelo terminal (se preferred):
```
python interface.py
```

### 2️⃣ Acessar no Navegador

Depois que rodar o `.bat`, abra seu navegador preferido (Chrome, Firefox, Edge, Safari):

```
http://localhost:5000
```

Você verá uma tela com 3 seções:

---

## 📅 Seção 1: Período de Busca

**O que faz?** Define qual período (meses) o bot vai coletar dados

**Como mudar:**
- **Mês Inicial**: Digite no formato `MM/YYYY`
  - Exemplo: `05/2025` (maio de 2025)
  
- **Mês Final**: Digite no formato `MM/YYYY`
  - Exemplo: `12/2025` (dezembro de 2025)

**Exemplos de períodos válidos:**
- `05/2025` a `12/2025` (8 meses)
- `11/2025` a `12/2025` (2 meses)
- `01/2025` a `06/2025` (6 meses)

---

## ⚙️ Seção 2: Configuração de Execução

### Máximo de Cidades

Define quantas cidades o bot deve processar:

- **`null`** (deixe assim normalmente) = Processa TODAS 295 cidades
- **`10`** = Processa apenas as 10 primeiras cidades (para teste)
- **`50`** = Processa apenas as 50 primeiras cidades

### Modo Rápido ⚡

**Deixe ATIVADO** (✅) para execução mais rápida:

| Modo | Tempo para 295 cidades |
|------|----------------------|
| ✅ Rápido | **3-6 horas** |
| ❌ Normal | **12-18 horas** |

---

## 💾 Botões de Ação

### Botão: "Salvar Configuração"

Salva as mudanças que você fez:
- Atualiza o arquivo `config.json`
- Nenhuma mudança entra em efeito até você clicar aqui
- ✅ Você verá uma mensagem verde confirmando

### Botão: "Rodar Bot Agora"

Executa o bot IMEDIATAMENTE:
- Abre uma janela do Chrome sozinha
- ⚠️ **Não feche a janela do Chrome!** O bot está trabalhando
- Pode ficar rodando das 3 a 18 horas dependendo das configurações
- 📋 Veja os logs para acompanhar o progresso

---

## 📋 Seção 3: Últimas Execuções

Mostra os últimos arquivos de log gerados pelos roboô:

- **Nome do arquivo**: `bot_run_YYYYMMDD_HHMM.log`
  - Exemplo: `bot_run_20250223_1300.log` (23 de fev 2025 às 13:00)
  
- **Data/hora**: Quando o bot foi executado

- **Clicar no log**: Mostra um preview (primeiras 500 caracteres)

---

## 🔄 Exemplo: Passo a Passo

### Cenário: Coletar dados de maio a dezembro 2025

**1.** Abra `iniciar_interface.bat`
   - Uma janela de comando abre
   - Mensagem: "Iniciando interface web..."

**2.** Abra seu navegador em: `http://localhost:5000`

**3.** Veja a interface carregada:
   - Mês Inicial: `05/2025` ✅ (já está preenchido)
   - Mês Final: `12/2025` ✅ (já está preenchido)
   - Modo Rápido: ✅ (ativado)
   - Máximo de Cidades: `null`

**4.** Clique em "💾 Salvar Configuração"
   - Mensagem verde: "✅ Configuração salva com sucesso!"

**5.** Clique em "▶️ Rodar Bot Agora"
   - Pergunta: "Deseja rodar o bot agora?"
   - Clique OK
   - Mensagem verde: "✅ Bot iniciado! Veja o Chrome se abrindo..."
   - Chrome abre sozinho com o site do TCE

**6.** Deixe rodando! 🤖
   - O bot vai levar 3-6 horas para processar tudo
   - Pode fechar a interface web (o bot continua)
   - Pode desligar a interface web a qualquer hora

**7.** Acompanhe o progresso
   - Veja a janela do Chrome (você vê as cidades sendo processadas)
   - Ou abra a interface novamente e veja os Logs

---

## ⚠️ Troubleshooting (Problemas Comuns)

### "Erro ao conectar em localhost:5000"

**Solução:**
1. Feche a interface (`Ctrl+C` na janela de comando)
2. Aguarde 5 segundos
3. Abra novamente: `iniciar_interface.bat`

### "A porta 5000 já está em uso"

**Solução:**
1. Você tem 2 janelas de interface abertas
2. Feche uma delas

### "O bot não inicia quando clico 'Rodar Agora'"

**Solução:**
1. Verifique se o terminal tem permissões de administrador
2. Tente rodando `rodar_bot.bat` manualmente
3. Verifique se o Chrome está instalado

### "Chrome abrirá, mas o TCE website não carrega"

**Solução:**
- Normal! Às vezes o site demora. Deixe o bot rodar.
- Se travar por muito tempo (> 2 minutos), feche o Chrome.

---

## 🗓️ Agendamento Automático (Task Scheduler)

Para o bot rodar **automaticamente toda sexta-feira às 13:00**, veja:
```
📄 AUTOMACAO.md
```

---

## 📧 Resumo de Arquivos

| Arquivo | Função |
|---------|--------|
| `iniciar_interface.bat` | Inicia a interface web (CLIQUE AQUI!) |
| `rodar_bot.bat` | Executa o bot direto (para Task Scheduler) |
| `config.json` | Configurações (salvo automaticamente pela interface) |
| `logs/` | Pasta com arqu logs de cada execução |
| `AUTOMACAO.md` | Guia de agendamento automático (Task Scheduler) |

---

## ✅ Checklist: Primeiros Passos

- [ ] Você abriu `iniciar_interface.bat`?
- [ ] O navegador carregou em `http://localhost:5000`?
- [ ] Você vê o formulário com Período, Configuração, e Logs?
- [ ] Você clicou em "Salvar Configuração"?
- [ ] Você clicou em "Rodar Bot Agora"?
- [ ] O Chrome abriu sozinho?
- [ ] Você vê o site do TCE no Chrome?

Se tudo ✅, **pronto!** O bot está trabalhando! 🎉

---

## 📞 Precisa de Ajuda?

Se algo não funcionar, check:
1. `AUTOMACAO.md` - Guia técnico completo
2. `DEBUG_STATUS.md` - Status da última execução
3. Pasta `logs/` - Arquivo `.log` mais recente com detalhes

Boa sorte! 🚀
