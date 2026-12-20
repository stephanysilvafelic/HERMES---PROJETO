# Fundamentos de Cibersegurança

Base de conhecimento usada pelo DIO Agent durante análises defensivas e conversas sobre AppSec e infraestrutura.

## 1. Vulnerabilidade, Ameaça e Risco

Esses três termos costumam ser confundidos, mas representam coisas diferentes:

- **Vulnerabilidade:** é uma fraqueza no código, na configuração ou no processo que pode ser explorada.  
  *Exemplo:* montar uma consulta SQL concatenando texto digitado pelo usuário.
- **Ameaça:** é qualquer evento ou agente com potencial de explorar uma vulnerabilidade e causar dano.  
  *Exemplo:* um atacante na internet tentando contornar uma tela de login ou uma falha operacional.
- **Risco:** é a combinação entre a **probabilidade** de uma ameaça explorar uma vulnerabilidade e o **impacto** que isso causaria ao negócio ou às pessoas.  
  *Exemplo:* um login com SQL Injection exposto na internet em um sistema com dados pessoais tem risco **alto/crítico**; o mesmo código isolado apenas em uma máquina de laboratório tem impacto imediato menor, mas continua sendo um risco alto se for para produção.

## 2. Tríade CIA (Confidencialidade, Integridade e Disponibilidade)

Toda análise de impacto verifica quais pilares da segurança são afetados:

| Pilar | Significado | Exemplo de violação |
|-------|-------------|---------------------|
| **Confidencialidade** | Só pessoas e sistemas autorizados devem ler a informação | Vazamento de senhas ou dados de clientes |
| **Integridade** | Dados e sistemas não podem ser alterados sem autorização | Modificação indevida de registros no banco de dados |
| **Disponibilidade** | O serviço precisa estar acessível quando for necessário | Queda de um servidor ou exclusão de tabelas críticas |

## 3. Como Avaliar Impacto, Probabilidade e Severidade

Para comparar casos diferentes com consistência, usamos uma escala qualitativa simples:

- **Impacto:**
  - *Baixo:* afeta dados não sensíveis ou ambiente descartável sem consequência relevante.
  - *Médio:* exposição limitada ou indisponibilidade temporária e contornável.
  - *Alto:* comprometimento de dados sensíveis, contas privilegiadas ou serviço essencial.
- **Probabilidade:**
  - *Baixa:* exige condições raras, acesso interno restrito ou múltiplas falhas encadeadas.
  - *Média:* possível para usuários autenticados ou com acesso parcial à rede.
  - *Alta:* explorável facilmente, sem autenticação ou exposto diretamente na internet.
- **Severidade sugerida (matriz simplificada):**

| Probabilidade \ Impacto | Baixo | Médio | Alto |
|-------------------------|-------|-------|------|
| **Baixa** | Baixa | Baixa | Média |
| **Média** | Baixa | Média | Alta |
| **Alta** | Média | Alta | Crítica |

## 4. Boas Práticas Essenciais de Desenvolvimento Seguro

- **Nunca confiar na entrada do usuário:** valide tipo, formato e tamanho no lado do servidor.
- **Consultas parametrizadas (Prepared Statements):** separam o comando SQL dos dados informados, eliminando *SQL Injection* na raiz.
- **Armazenamento seguro de senhas:** nunca salve senha em texto puro; utilize funções de hash próprias para senha (como `scrypt`, `bcrypt` ou `Argon2`) com *salt* único.
- **Princípio do menor privilégio:** usuários, aplicações e contas de banco devem ter apenas as permissões mínimas necessárias.
- **Exposição mínima:** em servidores, mantenha abertas somente as portas indispensáveis e proteja serviços administrativos com firewall, chaves SSH e MFA.
- **Defesa em profundidade:** não dependa de um único controle (combine validação no código, configuração segura, logs e monitoramento).
- **Revisão contínua (DevSecOps):** revise alterações de código e configuração antes de publicar em produção e valide novamente após cada correção.

## 5. Referências Conceituais de Mercado

- **OWASP Top 10:** lista das categorias mais críticas de falhas em aplicações web (por exemplo, *Injection*, *Broken Access Control* e *Security Misconfiguration*).
- **MITRE ATT&CK (visão defensiva):** base de conhecimento de táticas e técnicas usadas em ataques reais. Em análises de AppSec e infraestrutura, serve para entender o comportamento possível de uma ameaça e escolher os controles e alertas certos — por exemplo, associar *SQL Injection* em aplicação web exposta à técnica **T1190 (Exploit Public-Facing Application)**.
- **Princípio da mitigação verificável:** uma correção só está concluída depois de nova revisão do código ou configuração para confirmar que o problema foi eliminado e nenhuma nova falha foi introduzida.
