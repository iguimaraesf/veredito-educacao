# meetings/ — Registro de sessões de trabalho

Um arquivo por dia de trabalho, no padrao `AAAA-MM-DD_session.md`.

## Quem escreve aqui

| Skill | Quando | O que faz |
|---|---|---|
| `end-day-closure` | Fim do dia | Cria `AAAA-MM-DD_session.md` com o que foi feito, decisões, bloqueios e pendencias |
| `start-day-briefing` | Inicio do dia | **Le** os arquivos mais recentes para montar a abertura do dia |

## Convenção de crescimento

Um arquivo por dia útil gera ~250 arquivos por ano por projeto. Para não poluir a
raiz do diretorio:

- Mantenha no nível de `meetings/` apenas o **trimestre corrente**.
- Ao virar o trimestre, mova os anteriores para `meetings/_arquivo/AAAA-QN/`.
- O resumo condensado de cada dia continua acessivel em `docs/HISTORICO.md`,
  entao arquivar aqui não perde a linha do tempo.

## O que vai em cada arquivo

Decisões com o **porque**, bloqueios com **próxima ação**, e pendencias com
**onde parou**. O que já esta óbvio no `git log` não precisa ser repetido aqui —
este diretorio guarda o que o commit não conta.

## O que NAO vai aqui

Segredos, chaves de API, credenciais, dumps de dados de usuário.
