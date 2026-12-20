# Estudo e Defesa contra Ransomware e Keylogger com Python

Documentação prática desenvolvida para o desafio da **DIO**, seguindo o formato voltado a **estudo conceitual, detecção e defesa (*Blue Team*)**. Em vez de distribuir código malicioso, o repositório reúne a análise do funcionamento de **ransomware** e **keyloggers**, sinais de detecção, medidas de prevenção e dois utilitários **estritamente defensivos** em Python (monitoramento de integridade via SHA-256 e backup preventivo versionado).

---

## Sumário

1. [Objetivos do Projeto](#objetivos-do-projeto)
2. [Estrutura do Repositório](#estrutura-do-repositório)
3. [Entendendo as Ameaças (Visão Conceitual)](#entendendo-as-ameaças-visão-conceitual)
4. [Vetores Comuns de Infecção e Fator Humano](#vetores-comuns-de-infecção-e-fator-humano)
5. [Sinais de Detecção e Indicadores (IoCs)](#sinais-de-detecção-e-indicadores-iocs)
6. [Prática Defensiva em Python](#prática-defensiva-em-python)
7. [Estratégias de Prevenção e Defesa em Camadas](#estratégias-de-prevenção-e-defesa-em-camadas)
8. [Resposta a Incidentes](#resposta-a-incidentes)
9. [Reflexões e Aprendizados](#reflexões-e-aprendizados)
10. [Referências](#referências)

---

## Objetivos do Projeto

- Compreender, em nível conceitual, como **ransomware** e **keyloggers** atuam e quais riscos representam.
- Identificar como essas ameaças exploram falhas técnicas e brechas humanas (engenharia social / *phishing*).
- Aplicar **Python** de forma defensiva para detectar alterações inesperadas em arquivos e validar cópias de segurança.
- Organizar recomendações práticas de prevenção, monitoramento e resposta a incidentes.

---

## Estrutura do Repositório

```text
dio-defesa-malware-python/
├── README.md                              # Documentação principal do estudo
├── .gitignore                             # Ignora caches, backups locais e baselines temporárias
├── scripts/
│   ├── monitor_integridade.py             # Monitor de integridade de arquivos com SHA-256
│   └── backup_preventivo.py               # Backup datado com manifesto de integridade SHA-256
├── exemplos_teste/
│   ├── contrato_exemplo.txt               # Arquivo fictício para testes locais
│   ├── notas_estudo.txt                   # Arquivo fictício para testes locais
│   └── relatorio_teste.txt                # Arquivo fictício para testes locais
└── docs/
    ├── checklist-defesa.md                # Checklist prático de proteção
    └── plano-resposta-incidentes.md       # Passos de contenção e recuperação
```

---

## Entendendo as Ameaças (Visão Conceitual)

### Ransomware
Um **ransomware** é um tipo de software malicioso que busca tornar arquivos ou sistemas inacessíveis (geralmente por criptografia indevida ou bloqueio de acesso) e exige pagamento para supostamente devolvê-los.

**Etapas típicas em alto nível:**
1. **Acesso inicial:** entrada por anexos maliciosos, links de *phishing*, downloads não confiáveis ou vulnerabilidades sem correção.
2. **Reconhecimento e preparação:** identificação de pastas do usuário, compartilhamentos de rede e tentativas de comprometer backups locais acessíveis.
3. **Impacto:** alteração em massa de arquivos, dificultando ou impedindo a operação normal do sistema.
4. **Extorsão:** exibição de aviso solicitando resgate (pagar não garante recuperação e financia novos ataques).

### Keylogger
Um **keylogger** é um programa (ou dispositivo) projetado para registrar o que é digitado no teclado, podendo expor senhas, mensagens, tokens e dados pessoais ou corporativos.

**Comportamentos típicos em alto nível:**
1. **Execução na máquina da vítima:** geralmente chega embutido em instaladores falsos, documentos maliciosos ou após comprometimento prévio.
2. **Registro local:** observa eventos de teclado para armazenar texto digitado.
3. **Persistência e tentativa de ocultação:** busca continuar rodando após reinicializações e passar despercebido pelo usuário comum.
4. **Exfiltração:** tenta enviar os dados coletados para um servidor externo ou conta de e-mail controlada pelo atacante.

---

## Vetores Comuns de Infecção e Fator Humano

Grande parte dos incidentes não começa com falhas sofisticadas, mas com combinações simples de risco técnico e engenharia social:

| Vetor | Como costuma ocorrer | Por que funciona |
| --- | --- | --- |
| **Phishing (e-mail / mensagens)** | Boletos falsos, comprovantes, currículos ou avisos urgentes | Explora pressa, curiosidade ou medo do usuário |
| **Software pirata / cracked** | Instaladores baixados de fontes não oficiais | Usuário executa voluntariamente com permissões elevadas |
| **Sistemas desatualizados** | Falhas conhecidas sem patch aplicado | Permite entrada automática sem depender de clique |
| **Permissões excessivas** | Uso diário como Administrador / `root` | Amplifica o estrago se algo indevido for executado |
| **Senhas fracas e sem MFA** | Reutilização de credenciais | Facilita acesso remoto inicial (ex.: RDP, VPN, e-mail) |

---

## Sinais de Detecção e Indicadores (IoCs)

| Ameaça | Sinais comuns no dispositivo / rede |
| --- | --- |
| **Possível Ransomware** | Alteração repentina de muitos arquivos em sequência; surgimento de extensões desconhecidas; uso elevado de disco/CPU sem justificativa; falha ao abrir documentos que funcionavam antes; tentativas de apagar cópias de restauração. |
| **Possível Keylogger** | Processos desconhecidos iniciando junto com o sistema; consumo anômalo de recursos em segundo plano; conexões de saída periódicas para IPs/domínios não reconhecidos; alertas de antivírus/EDR sobre interceptação de entrada. |

---

## Prática Defensiva em Python

Os dois scripts em `scripts/` usam **apenas a biblioteca padrão do Python 3** (não exigem instalação de pacotes externos) e demonstram controles práticos de proteção e detecção sobre a pasta `exemplos_teste/`.

### 1. Monitor de Integridade de Arquivos (`monitor_integridade.py`)

Gera uma linha de base (*baseline*) com o hash **SHA-256** de cada arquivo. Em uma verificação futura, qualquer alteração, remoção ou criação de arquivo inesperado gera alerta imediato — o mesmo princípio usado em ferramentas de *File Integrity Monitoring (FIM)*.

```bash
# 1. Criar a linha de base (baseline) dos arquivos de teste
python scripts/monitor_integridade.py baseline exemplos_teste

# 2. Verificar se algum arquivo foi alterado, apagado ou criado
python scripts/monitor_integridade.py verificar exemplos_teste
```

> **Experimento seguro:** após gerar a baseline, edite manualmente uma linha de `exemplos_teste/notas_estudo.txt` ou crie um arquivo novo e rode `verificar` novamente para ver o script apontando exatamente `[MODIFICADO]` ou `[NOVO]`.

### 2. Backup Preventivo com Validação (`backup_preventivo.py`)

Cria cópias datadas (*snapshots*) dos arquivos de teste e salva um `manifesto_sha256.json` para confirmar que o backup não foi corrompido.

```bash
# 1. Criar um snapshot datado em ./backups/
python scripts/backup_preventivo.py criar exemplos_teste

# 2. Validar a integridade do snapshot criado (troque pelo nome da pasta gerada)
python scripts/backup_preventivo.py verificar backups/backup_YYYYMMDD_HHMMSS
```

> **Importante:** um backup salvo na mesma máquina protege apenas contra erros simples ou testes locais. Contra ransomware real, é indispensável seguir a **regra 3-2-1**, mantendo pelo menos uma cópia **offline** ou **imutável**.

---

## Estratégias de Prevenção e Defesa em Camadas

| Camada | Controle | Papel na Proteção |
| --- | --- | --- |
| **Endpoint** | Antivírus / EDR atualizado | Detecta comportamentos maliciosos (alteração em massa, persistência) |
| **Rede** | Firewall e segmentação | Bloqueia conexões de saída indevidas (exfiltração) e restringe portas administrativas |
| **Execução** | *Sandboxing* e lista de permissões | Isola arquivos suspeitos antes de rodarem no ambiente real |
| **Dados** | Regra de Backup **3-2-1** | 3 cópias, em 2 mídias distintas, sendo 1 offline/fora do local |
| **Acesso** | Menor privilégio + MFA | Limita o impacto de contas comprometidas e protege contra credenciais capturadas |
| **Manutenção** | Patches e atualizações | Corrige vulnerabilidades antes que sejam exploradas |
| **Pessoas** | Conscientização contínua | Reduz cliques em phishing, anexos suspeitos e uso de software pirata |

Confira também o checklist completo em [`docs/checklist-defesa.md`](docs/checklist-defesa.md).

---

## Resposta a Incidentes

Em caso de suspeita de infecção real, o resumo das ações recomendadas está detalhado em [`docs/plano-resposta-incidentes.md`](docs/plano-resposta-incidentes.md):

1. **Isolar** o equipamento da rede (Wi-Fi/cabo) imediatamente para evitar propagação ou envio contínuo de dados.
2. **Não desligar abruptamente** antes de acionar suporte especializado, caso seja necessário preservar evidências em memória.
3. **Não pagar resgate** e não tentar soluções improvisadas em arquivos originais.
4. **Investigar e limpar** em ambiente seguro, trocando senhas e revogando sessões a partir de **outro dispositivo limpo**.
5. **Restaurar** somente a partir de backups confiáveis e verificados.

---

## Reflexões e Aprendizados

- A segurança eficaz não depende de uma única ferramenta, mas da soma de **camadas independentes** (pessoas, processos e tecnologia).
- Mesmo controles simples escritos em Python — como comparar hashes **SHA-256** e conferir manifestos de backup — ilustram bem como equipes defensivas detectam anomalias cedo e garantem uma recuperação confiável.
- Contra **keyloggers**, autenticação multifator (**MFA**) e gerenciadores de senhas reduzem drasticamente o impacto caso uma senha isolada seja exposta.
- Contra **ransomware**, o controle que mais evita prejuízo irreversível continua sendo **backup testado e isolado (offline/imutável)** combinado com atualizações e conscientização.

---

## Referências

- [Python — Documentação Oficial](https://docs.python.org/3/)
- [CERT.br — Cartilha de Segurança para Internet](https://cartilha.cert.br/)
- [CISA — StopRansomware Guide](https://www.cisa.gov/stopransomware)
- [NIST Cybersecurity Framework (CSF)](https://www.nist.gov/cyberframework)
- [OWASP — Cheat Sheet Series](https://cheatsheetseries.owasp.org/)
- [GitHub Docs — Sintaxe de Markdown](https://docs.github.com/pt/get-started/writing-on-github)
