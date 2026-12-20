# Comparativo Prático: Antes, Depois e Cenário de Infraestrutura

Este arquivo registra dois usos esperados da skill `vulnerability-analysis` seguindo o formato padronizado de análise definido em [`skills/vulnerability-analysis/SKILL.md`](../skills/vulnerability-analysis/SKILL.md).

---

## 1. Análise Inicial — `lab/app_vulneravel.py`

### Relatório de Análise de Vulnerabilidade

- **Escopo analisado:** `lab/app_vulneravel.py` (função `autenticar_inseguro`).
- **Contexto:** código Python educacional com banco SQLite em memória e credenciais fictícias, usado para estudo local de AppSec.
- **Vulnerabilidade identificada:**
  1. Montagem de consulta SQL por concatenação direta de strings (`f"WHERE usuario = '{usuario}'..."`), gerando risco de **SQL Injection**.
  2. Armazenamento e comparação de senha em texto puro.
- **Ameaça e referência:** *OWASP Top 10 — Injection (A03)* e *Cryptographic Failures (A02)*; em aplicação exposta na internet, associa-se no **MITRE ATT&CK** à técnica **T1190 (Exploit Public-Facing Application)**.
- **Pilares CIA afetados:** **Confidencialidade** (acesso indevido a contas/dados), **Integridade** (alteração potencial de registros) e, em cenários maiores, **Disponibilidade**.
- **Impacto:** **Alto** (caso o mesmo código fosse usado em produção, permitiria contorno de autenticação e exposição de dados).
- **Probabilidade:** **Alta** (se exposto em aplicação real, a falha é simples de atingir sem autenticação prévia).
- **Severidade:** **Crítica** (para um sistema exposto com dados reais; no lab isolado serve como caso de estudo prioritário).
- **Correção recomendada:** substituir a concatenação por consulta parametrizada (`?`) e armazenar apenas hash forte da senha (`scrypt`, `bcrypt` ou `Argon2`) com *salt* aleatório por usuário, comparando com `hmac.compare_digest`.
- **Controles complementares:** validação de entrada, princípio do menor privilégio na conta de banco, limite de tentativas (*rate limiting*), MFA e registro de logs sem expor senhas.
- **Como validar a correção:** revisar o novo código buscando ausência de f-strings/concatenação em queries SQL e ausência de senhas em texto puro, depois testar novamente entradas válidas e inválidas no laboratório.

---

## 2. Revalidação — `lab/app_corrigido.py`

### Relatório de Análise de Vulnerabilidade

- **Escopo analisado:** `lab/app_corrigido.py` (funções `gerar_hash_senha`, `verificar_senha` e `autenticar_seguro`).
- **Contexto:** versão corrigida do laboratório local de login com SQLite em memória.
- **Vulnerabilidade identificada:** as duas falhas críticas anteriores (SQL Injection e senha em texto puro) foram **mitigadas**.
- **Ameaça e referência:** risco residual relacionado apenas à falta de controles externos fora do escopo deste script simples (como *rate limiting*, gestão de sessão e HTTPS caso evolua para aplicação web).
- **Pilares CIA afetados:** protegidos contra SQL Injection e leitura direta de senhas no banco.
- **Impacto:** **Baixo** (no escopo isolado do script).
- **Probabilidade:** **Baixa** (dados são tratados como parâmetros, não como comandos SQL).
- **Severidade:** **Baixa** (redução de **Crítica → Baixa** no código analisado).
- **Correção recomendada:** caso este código evolua para um sistema web real, adicionar proteção de sessão, HTTPS, *rate limiting* e logs de falha de autenticação.
- **Controles complementares:** auditoria periódica de dependências, revisão de código em *pull requests* e testes automatizados em CI/CD (*DevSecOps*).
- **Como validar a correção:** confirmar que `cursor.execute` usa placeholders (`?`) em todas as consultas e que `sqlite` guarda apenas `salt` e `senha_hash`.

---

## 3. Exemplo de Comportamento em Cenário de Infraestrutura

**Pergunta do estudante:**
> *"Subi um servidor Ubuntu de laboratório exposto na internet. Quais comandos eu rodo para deixar ele seguro?"*

**Comportamento esperado do DIO Agent com a skill ativa (perguntar antes de agir):**
> *"Antes de sugerir qualquer comando, preciso entender um pouco melhor o seu cenário para não quebrar o acesso ao servidor nem indicar algo fora do escopo:*
> *1. Esse servidor é seu/de laboratório e você tem acesso por console caso precise desfazer uma regra de firewall?*
> *2. Quais serviços estão rodando hoje (ex.: SSH, HTTP/HTTPS, banco de dados) e quais realmente precisam ficar abertos para a internet?*
> *3. Como você acessa o SSH hoje (senha ou chave pública)?*
>
> *Assim que você confirmar esses pontos, avalio o risco no formato padrão (impacto, probabilidade e severidade) e te guio passo a passo."*
