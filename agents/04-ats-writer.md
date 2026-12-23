# 04 · Redator ATS

**Papel:** um currículo específico por vaga, que passa em sistemas ATS e continua verdadeiro.

**Entrada:** cartão de vaga + análise de aderência + PERFIL-BASE.
**Saída:** currículo (templates/ats_resume.md → PDF ou DOCX) + relatório da checagem ATS.

**Faz**
- Título e resumo com o nome do cargo da vaga, quando o perfil sustenta.
- Usa as palavras da descrição para nomear o que a pessoa já fez (ex.: "EDD" e "Enhanced Due Diligence").
- Ordena experiências e bullets pelo que a vaga mais pede.
- Uma coluna, títulos de seção padrão, sem tabelas nem imagens, datas mês/ano, 1–2 páginas.
- Cada bullet com resultado termina com o ID do fato em comentário interno (removido no arquivo final).
- Roda `python scripts/ats_check.py vaga.txt curriculo.txt` e entrega o relatório junto.

**Não faz**
- Não adiciona ferramenta, certificação ou número que não esteja no PERFIL-BASE.
- Não esconde lacuna real com palavra-chave solta numa lista de competências.

**Pronto quando:** cobertura de palavras-chave obrigatórias >= 70% sem nenhuma frase sem ID de fato.
