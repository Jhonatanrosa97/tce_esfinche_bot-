# Configuração Google Sheets API

## Passo 1: Criar credenciais no Google Cloud Console

1. Acesse: https://console.cloud.google.com/
2. Crie um novo projeto (ou use existente)
3. Ative a **Google Sheets API** e **Google Drive API**:
   - Menu > APIs e Serviços > Biblioteca
   - Pesquise "Google Sheets API" → Ativar
   - Pesquise "Google Drive API" → Ativar

4. Crie uma conta de serviço:
   - Menu > APIs e Serviços > Credenciais
   - Criar credenciais > Conta de serviço
   - Nome: "tce-bot" (ou qualquer nome)
   - Clique em "Criar e continuar"
   - Pule as permissões (clique em "Concluir")

5. Baixe a chave JSON:
   - Clique na conta de serviço criada
   - Aba "Chaves" > Adicionar chave > Criar nova chave
   - Tipo: JSON
   - Baixar o arquivo

6. Renomeie o arquivo baixado para **credentials.json**
7. Coloque o arquivo na pasta raiz do projeto:
   ```
   tce_esfinche_bot/
   |-- credentials.json  ← AQUI
   |-- main.py
   |-- ...
   ```

## Passo 2: Compartilhar a planilha

1. Abra o arquivo **credentials.json**
2. Copie o email que está em `"client_email"` (algo como: nome@projeto.iam.gserviceaccount.com)
3. Abra sua planilha do Google Sheets
4. Clique em "Compartilhar"
5. Cole o email da conta de serviço
6. Permissão: **Editor**
7. Clique em "Enviar"

## Passo 3: Instalar dependências

Execute no terminal:
```bash
pip install -r requirements.txt
```

## Passo 4: Rodar o robô

```bash
python main.py
```

---

**IMPORTANTE**: Nunca commite o arquivo `credentials.json` no Git (já está no .gitignore).
