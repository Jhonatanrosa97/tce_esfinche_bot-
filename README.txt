================================================================================
  BOT TCE E-SFINGE v1.0.0
  Automatizador de Coleta de Dados - Prefeituras
================================================================================

O QUE EH ISSO?
==============
Robot automatizado que coleta dados de municipios do TCE E-Sfinge pela internet.
Processa ate 295 cidades em 3-6 horas (modo rapido) ou 12-18 horas (modo seguro).


COMECO RAPIDO (3 PASSOS)
========================

1. EXECUTAR
   - Descompacte a pasta BotTCE
   - Clique 2x em: INICIAR_BOT.bat  (ou BotTCE.exe)


2. CONFIGURAR (Interface abre em http://localhost:5000)
   - Mes Inicial: Ex. 05/2025
   - Mes Final: Ex. 12/2025
   - Maximas de Cidades: Escolha 5, 10, 20, 50, 100 ou 295
   - Modo Rapido: Deixe LIGADO (mais rapido)
   - ID Planilha Google Sheets: IMPORTANTE! Cole aqui
   
   Clique: SALVAR CONFIGURACAO


3. RODAR
   - Clique: RODAR BOT AGORA
   - Chrome abre automaticamente
   - Faca LOGIN com credenciais de prefeitura
   - Bot comeca a coletar dados automaticamente
   - Planilha atualiza em TEMPO REAL
   - Chrome fecha automaticamente ao terminar


COMO CONSEGUIR O ID DA PLANILHA GOOGLE?
========================================
1. Abra sua planilha no Google Sheets
2. Copie TUDO que esta entre /d/ e /edit na URL:
   
   https://docs.google.com/spreadsheets/d/[COPIE_ISTO]/edit
                                           ^^^^^^^^^^^


QUAL ESTRUTURA A PLANILHA DEVE TER?
===================================
- COLUNA A: Nome das cidades (Agua Doce, Alfeu Moreira, Angelina, ...)
- COLUNAS B+: Meses (05/2025, 06/2025, 07/2025, etc)
- VALORES: "Enviado", "Em Atraso - Varios problemas", etc


TESTES RECOMENDADOS
====================
Antes de rodar com muitas cidades, faca esses testes:

[ ] Teste 1 - Startup (2 minutos)
    - Cidades: 1
    - Modo: Rapido
    - Resultado: Bot inicia, Chrome abre, Chrome fecha

[ ] Teste 2 - Funcional (5-10 minutos)
    - Cidades: 5
    - Modo: Rapido
    - Resultado: Coleta dados e atualiza planilha

[ ] Teste 3 - Media Escala (30 minutos)
    - Cidades: 50
    - Modo: Rapido
    - Resultado: Processa tudo correto


PROBLEMAS COMUNS
================

"Chrome nao abre"
  -> Instale Google Chrome (nao Edge, nao Firefox)
  -> Feche outras abas abertas do Chrome antes de rodar


"Failed to fetch" na interface
  -> Aguarde 5 segundos e tente novamente
  -> Verifique conexao de internet


"Planilha nao atualiza"
  -> Copie ID DIRETO da URL (nao digite manualmente)
  -> Verifique se tem permissao de EDITAR na planilha
  -> Abra a planilha em outra aba (vera atualizacoes em tempo real)


"Bot muito lento"
  -> Desabilite "Modo Rapido" se quer mais seguranca
  -> Reduza numero de cidades para testes


REQUISITOS DE MAQUINA
=====================
- Windows 10 ou 11 (64-bit)
- Google Chrome instalado
- 4GB RAM minimo
- Internet estavel
- Credenciais de prefeitura (para login no TCE)


ARQUIVOS INCLUSOS
=================
BotTCE.exe               <- EXECUTE ISTO (programa principal)
INICIAR_BOT.bat          <- Atalho para iniciar
config.json              <- Configuracao salva (editavel)
GUIA_CLIENTE.md          <- Guia mais detalhado
ENTREGA_CLIENTE.md       <- Documentacao tecnica


COMO RODAR
==========
Opcao 1 (Recomendado - Sem instalacao):
  - Clique 2x em: BotTCE.exe
  - Interface abre em http://localhost:5000

Opcao 2 (Com instalacao):
  - Use o arquivo BotTCE-Setup.exe
  - Escolha pasta para instalar
  - Atalho criado no Desktop


VELOCIDADE ESPERADA
===================
Modo RAPIDO (recomendado):
  -  5 cidades: ~2-3 minutos
  - 10 cidades: ~5-10 minutos
  - 50 cidades: ~30-40 minutos
  - 295 cidades: ~3-6 horas

Modo SEGURO (mais lento):
  -  5 cidades: ~5-8 minutos
  - 10 cidades: ~15-20 minutos
  - 50 cidades: ~1.5-2 horas
  - 295 cidades: ~12-18 horas


DICAS IMPORTANTES
=================
✓ Sempre comece testando com 5 cidades
✓ Deixe computador LIGADO enquanto bot roda
✓ NAO feche Chrome enquanto bot estiver executando
✓ Planilha atualiza em TEMPO REAL (abra em outra aba para acompanhar)
✓ Console (janela preta) mostra progresso detalhado
✓ Logs salvos em pasta "logs/" (para diagnostico)


O QUE FAZER SE DAR ERRO
=======================
1. Olhe a JANELA PRETA (console) - mostra erro exato
2. Veja pasta "logs/" - arquivo .log mais recente tem detalhes
3. Leia "PROBLEMAS COMUNS" acima
4. Se ainda nao resolver, anote EXATAMENTE o mensagem de erro e mande para o email : Jhonatan.oliveira@betha.com.br


LOGOUT / FECHAR
===============
- Chrome fecha AUTOMATICAMENTE quando bot termina
- Interface continua rodando (para fazer outro teste)
- Para fechar tudo: Feche a janela da interface ou aperte Ctrl+C na janela preta


CONFIGURACOES AVANCADAS (arquivo config.json)
==============================================
Depois que rodar primeira vez, arquivo config.json eh criado.
Pode editar com Bloco de Notas se quiser:

{
  "datas": {
    "mes_inicio": "05/2025",    <- formato MM/YYYY
    "mes_fim": "12/2025"        <- formato MM/YYYY
  },
  "execucao": {
    "max_cidades": 10,          <- null = todas as 295
    "fast_mode": true           <- true = rapido, false = seguro
  },
  "google_sheets": {
    "spreadsheet_id": "SEU_ID_AQUI"
  }
}


SUPORTE
=======
Se tiver duvidas:
1. Releia este arquivo
2. Verifique GUIA_CLIENTE.md para mais detalhes
3. Olhe console (janela preta com logs)
4. Teste com 5 cidades para isolar problema


DESENVOLVEDOR / SUPORTE
=======================
Nome: Jhonatan Rosa
Email Comercial: Jhonatan.oliveira@betha.com.br
Email Pessoal: Jhonatan_btm@hotmail.com

Duvidas, suporte ou solicitacoes de melhorias: entre em contato!

================================================================================
Versao: 1.0.0
Data: Fevereiro 2026
Desenvolvido por: Jhonatan Rosa

© 2026 - Propriedade Intelectual Reservada
