# 🔍 Guia de Pesquisa por Cidade Específica

## O que é?

Agora você pode processar **apenas UMA ciudad específica** em vez de todas as 110 cidades Betha. Isso é útil para:

- ✅ **Testes rápidos** - Testar uma cidade problemática sem processar todas
- ✅ **Atualizações pontuais** - Atualizar só uma cidade que ficou atrasada
- ✅ **Diagnóstico** - Verificar cidades com muitos atrasos
- ✅ **Desenvolverdis** - Debugar problemas em cidades específicas

---

## Como Usar?

### 1️⃣ Abrir BotTCE.exe

Digite a senha de acesso TCE quando solicitado.

### 2️⃣ No formulário, vá até a seção "⚙️ Configuração de Execução"

Você verá o novo campo:
```
🔍 Pesquisar Cidade Específica (opcional):
```

### 3️⃣ Selecione ou Digite o Nome da Cidade

**Opção A - Digitar:**
- Comece a digitar o nome da cidade (ex: "Abdon")
- Uma **lista com sugestões** aparecerá
- Clique na cidade desejada

**Opção B - Deixar em Branco:**
- Se não preencher, o bot processará **todas as 110 cidades**

### 4️⃣ Configurar os Outros Campos Normalmente

```
Meses: 11/2025 até 12/2025
Rápido: ☑ (deixe marcado para botar mais rápido)
Spreadsheet ID: 1AYJMoVHSm_Mr16rT-BXbUDn2Rs-4ydPGOzzyRbLfNzw
```

### 5️⃣ Clicar em "💾 Salvar Configuração"

As mudanças serão salvas na config.

### 6️⃣ Clicar em "▶️ Rodar Bot Agora"

O bot processará **apenas a cidade escolhida** para os meses especificados!

---

## Exemplo Prático

**Cenário:** Você quer testar "Abdon Batista" para os meses 11/2025 e 12/2025

```
1. Campo "Pesquisar Cidade": Digite "abdon"
2. Clique em "Abdon Batista" na lista
3. Mês Inicial: 11/2025
4. Mês Final: 12/2025
5. Máximo de Cidades: (este campo é ignorado quando há cidade específica)
6. Clique em "Salvar Configuração"
7. Clique em "Rodar Bot Agora"
```

**Resultado:** O bot processará APENAS Abdon Batista para nov/2025 e dez/2025
⏱️ **Tempo estimado:** ~2-5 minutos (em vez de horas!)

---

## 🎯 Referência Rápida

| Situação | Como Usar |
|----------|-----------|
| Processar **todas as cidades** | Deixe o campo vazio |
| Processar **uma cidade** | Digite ou selecione na lista |
| Testar a **cidade problemática** | Busque e selecione |
| Atualizar **Abdon Batista** apenas | Digite "Abdon" → Selecione → Rodar |

---

## ⚡ Dicas

✨ **Busca faz accent** → Digite "Acegua" ou "Aceguá" (funciona!)
✨ **Busca não diferencia maiúscula/minúscula** → "abdon batista" = "Abdon Batista"
✨ **Autocomplete simples** → Mostra até 10 sugestões
✨ **Campo é opcional** → Se deixar vazio, processa todas

---

## Versão

**BotTCE v1.0.1** 
- Compilado: 25/02/2026 às 14:02
- Tamanho: 42MB
- Novo: Pesquisa de cidade específica ✨
