# job-search-agents

**Uma busca de emprego dividida em agentes, com regras que impedem o currículo de mentir.**
A team of job-search agents with rules that keep every tailored resume truthful.

![tests](https://github.com/tavarestn/job-search-agents/actions/workflows/ci.yml/badge.svg)
![license](https://img.shields.io/badge/license-MIT-green)

| | |
|---|---|
| **Problema** | Assistentes de IA geram currículos "otimizados para ATS" inventando números e ferramentas, e se candidatam em massa sem critério. |
| **Solução** | Uma base de fatos com ID tirada do LinkedIn, regras fixas, metas, quatro níveis de autonomia e oito agentes com papéis separados. |
| **Prova** | `scripts/ats_check.py` mede a cobertura de palavras-chave e **reprova qualquer linha com número que não aponte para um fato da base**. |
| **Usar** | Cole o [MUSE_SETUP.md](MUSE_SETUP.md) no seu assistente, ou instale a [skill](skill/job-search-agents/SKILL.md) no Claude. |

## Como funciona

```mermaid
flowchart LR
  L[LinkedIn + currículos] --> C[1 Curador de Perfil]
  C --> P[(PERFIL-BASE<br/>fatos com ID)]
  G[Metas + regras + autonomia] --> O[0 Orquestrador]
  O --> S[2 Caçador de Vagas] --> A[3 Analista de Aderência]
  A --> W[4 Redator ATS] --> K{ats_check.py}
  P --> A & W
  K -- passou --> X[6 Agente de Candidatura]
  K -- falhou --> W
  X --> T[7 Controlador<br/>tracker.csv]
  T --> O
```

1. **Primeiro passo, sempre:** o assistente lê o seu LinkedIn e monta o `PERFIL-BASE`, um arquivo
   em que cada experiência, resultado e ferramenta tem um ID e uma fonte. O que não está escrito em
   lugar nenhum vira pergunta, não suposição.
2. **Regras fixas:** nada é inventado; cada frase de resultado do currículo cita o ID do fato.
   Senhas, códigos, pagamentos e perguntas sensíveis sempre voltam para você.
3. **Metas:** cargos, senioridade, modelo de trabalho, ritmo semanal e nota mínima de aderência.
4. **Autonomia em níveis:** de 0 (só observa) a 3 (envia sozinho dentro de limites). Começa no 1.
5. **Uma equipe, não um robô:** quem escreve o currículo não envia; quem envia não reescreve.

## Arquivos

| Pasta | O que tem |
|---|---|
| [MUSE_SETUP.md](MUSE_SETUP.md) | Prompt completo para configurar um assistente (Muse ou outro) |
| [skill/](skill/job-search-agents/SKILL.md) | A mesma lógica como skill do Claude |
| [agents/](agents) | O cartão de cada agente: papel, entrada, saída, o que não faz, quando para |
| [templates/](templates) | Perfil-base, banco de respostas, metas, cartão de vaga, currículo e planilha |
| [scripts/ats_check.py](scripts/ats_check.py) | Checagem antes de enviar: palavras-chave, layout ATS e rastreio de fatos |

## Checagem antes de enviar

```bash
python scripts/ats_check.py examples/job.txt examples/resume.md --min 70
```

```
Keyword coverage: 75.0%  (18/24)
Missing: compliance, investigations, transaction monitoring, snowflake, sar, str
Layout: ok
Lines with numbers but no fact ID: 1
   - Handled 40 complaints a day.
```

A linha "Handled 40 complaints a day" é reprovada porque o número não tem um fato de origem.
Ou ele entra no `PERFIL-BASE` com fonte, ou sai do currículo.

## Privacidade

Os exemplos usam uma pessoa fictícia. Guarde o seu `PERFIL-BASE` e o banco de respostas fora de
repositórios públicos (a pasta `private/` já está no `.gitignore`).

## Licença

MIT.
