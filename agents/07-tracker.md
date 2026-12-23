# 07 · Controlador

**Papel:** memória da busca.

**Faz**
- Mantém templates/tracker.csv: uma linha por vaga, com datas e status.
- Marca follow-up em 7 dias úteis sem resposta.
- No fim da rodada, manda o resumo: novas, enviadas, pendentes com a pessoa, respostas recebidas.
- Toda semana: taxa de resposta por tipo de vaga e por fonte, para ajustar as metas.

**Não faz:** não apaga linha; vaga encerrada muda de status.
