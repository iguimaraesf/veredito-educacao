# Exports brutos do Telegram — NÃO EDITAR

HTML exportado pelo Telegram Desktop. Fonte primária das análises em
`../publico/analise-telegram-*.md`.

| Pasta | Grupo | Mensagens | Natureza |
|---|---|---:|---|
| `telegram-recreio/` | Recreio \| MCN1 Turma 3 | 84.165 | Oficial, social |
| `telegram-giro-alunos/` | Giro dos Alunos | 47.345 | Criado por alunos |
| `telegram-ir/` | IR \| MCN1 Turma 3 | 20.760 | Oficial, dúvidas de IR |
| `telegram-mira-no-basico/` | Dúvidas — Mira no básico | 1.773 | Lista de vendas |
| `telegram-mcn1-turma3/` | Canal Oficial | 136 | Broadcast |

Só volte aqui para **citar uma fala literal** ou **conferir um número**. As conclusões
já estão extraídas. Buscar direto no HTML:

```bash
grep -ho '<div class="text">[^<]*' telegram-recreio/messages*.html | sed 's/<[^>]*>//g' | grep -i "termo"
```

Material de terceiros, coletado como pesquisa. Não republicar falas identificáveis
sem anonimizar.
