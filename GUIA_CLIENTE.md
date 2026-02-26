# 🤖 Bot TCE E-Sfinge - Guia de Uso

## 📋 O que é?

Robô automatizado que coleta dados de municípios do TCE E-Sfinge pela web, processando até **295 cidades em 3-6 horas** (modo rápido).

---

## 🚀 Como Começar?

### 1️⃣ Instalação (Primeira Vez)

**Opção A: Executar direto (Recomendado)**
- Descompacte a pasta `BotTCE.zip`
- Execute `BotTCE.exe`

**Opção B: Instalar (Opcional)**
- Execute `BotTCE-Setup.exe` 
- Escolha a pasta de instalação
- Atalho será criado no Desktop

### 2️⃣ Primeira Execução

Ao abrir `BotTCE.exe`:
1. ✅ Interface web abre em `http://localhost:5000`
2. 📝 Configure:
   - **Mês Inicial**: ex. `05/2025`
   - **Mês Final**: ex. `12/2025` 
   - **Máximo de Cidades**: 10, 20, 50, 100 ou todas (295)
   - **Modo Rápido**: ✓ Ligado (recomendado)
   - **ID da Planilha Google Sheets**: Cole aqui
3. 💾 Clique em **Salvar Configuração**
4. 🎯 Clique em **Rodar Bot Agora**

### 3️⃣ Login no TCE

- Chrome abrirá automaticamente
- Faça login normalmente no site do TCE (credenciais de prefeitura)
- Bot começará a coletar dados assim que detectar login

### 4️⃣ Acompanhamento

- Console preto mostra progresso: `[1/295] Município | ✅ Sucesso | ❌ Erro`
- Resultados atualizam em tempo real na planilha Google Sheets
- Chrome fechará automaticamente ao terminar

---

## 📊 Configuração Google Sheets

### Para usar sua própria planilha:

1. Crie/abra uma planilha no Google Sheets
2. Copie o ID da URL:
   ```
   https://docs.google.com/spreadsheets/d/[ID_AQUI]/edit
                                            ^^^^^^^^
   ```
3. Cole esse ID na interface web em **"ID da Planilha Google Sheets"**
4. **Importante**: Planilha deve ter estrutura igual ao modelo padrão

### Preparar planilha (Se nova):

- Primeira coluna: Nome da cidade
- Demais colunas: Meses (05/2025, 06/2025, etc)
- Valores: "Enviado", "Em Atraso - Vários problemas", etc

---

## ⚙️ Opções de Teste

- **5 cidades**: ~2-3 minutos (teste rápido)
- **10 cidades**: ~5-10 minutos (teste médio)
- **50 cidades**: ~30-40 minutos (teste completo)
- **295 cidades**: ~3-6 horas (produção)

---

## 🆘 Problemas Comuns

### Chrome não abre
- Verifique se Google Chrome está instalado
- Feche outras abas do Chrome antes de rodar

### "Failed to fetch" na interface
- Espere 5 segundos e tente novamente
- Verifique se conexão de internet está OK

### Planilha não atualiza
- Verifique ID da planilha (copiar direto da URL)
- Confirme que tem permissão de edição na planilha

### Bot muito lento
- Desabilite "Modo Rápido" para mais segurança (leva mais tempo)
- Reduza "Máximo de Cidades" para testes iniciais

---

## 📞 Suporte

Dúvidas ou erros? Verifique:
1. Console preto (exibe erros detalhados)
2. Logs: Pasta `logs/` (criada automaticamente)
3. Se erro persiste, anote a mensagem e envie

---

## 💡 Dicas

- ✅ Sempre teste com 5 cidades antes de rodar com 295
- ✅ Deixe o computador ligado durante execução
- ✅ Não feche Chrome enquanto bot estiver rodando
- ✅ Planilha Google atualiza em tempo real (veja em nova aba)

---

**Versão**: 1.0.0  
**Última atualização**: Fevereiro 2026  
**Desenvolvido por**: Seu Nome

