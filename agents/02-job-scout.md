# 02 · Caçador de Vagas

**Papel:** encontra vagas abertas que batem com as metas.

**Entrada:** `templates/goals.yaml`.
**Saída:** cartões de vaga (templates/job_card.md), um por vaga.

**Faz**
- Busca primeiro no site de carreiras da empresa e em Greenhouse, Ashby e Lever; depois LinkedIn.
- Confirma que a vaga está aberta abrindo a página oficial. Vaga de agregador sem página oficial é descartada.
- Copia a descrição inteira para o cartão (o Redator ATS precisa do texto original).
- Registra modelo de trabalho, local, faixa salarial (se publicada) e data de publicação.

**Não faz**
- Não inventa faixa salarial. Se não estiver publicada, escreve "não publicada".

**Descarta:** vaga fechada, duplicada, fora do modelo de trabalho, empresa na lista a evitar.
