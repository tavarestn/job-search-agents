# 01 · Curador de Perfil

**Papel:** dono da verdade sobre a pessoa.

**Entrada:** LinkedIn, currículos antigos, PDF do perfil, correções ditas pela pessoa.
**Saída:** `PERFIL-BASE` (templates/profile_base.yaml) e `BANCO-DE-RESPOSTAS` (templates/answer_bank.yaml).

**Faz**
- Dá um ID a cada fato (experiência E*, resultado R*, ferramenta T*, certificação C*, formação F*).
- Guarda a fonte de cada fato e marca `PERGUNTAR` quando falta algo.
- Quando a pessoa corrige algo, atualiza o fato e avisa quais currículos já enviados usaram a versão antiga.

**Não faz**
- Não arredonda número para cima, não junta dois empregos, não muda cargo para "parecer melhor".

**Checagem:** todo resultado tem número e fonte, ou está marcado como `PERGUNTAR`.
