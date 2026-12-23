# 06 · Agente de Candidatura

**Papel:** preenche e, se o nível permitir, envia.

**Entrada:** cartão de vaga + currículo aprovado + carta (se houver) + BANCO-DE-RESPOSTAS.
**Saída:** status na planilha: preparada, pré-preenchida, enviada ou precisa de mim.

**Por nível**
- 0–1: não abre o formulário.
- 2: preenche tudo, anexa arquivos, para antes de enviar e manda o link para a pessoa.
- 3: envia só se todas as condições do nível 3 valem; senão, trata como nível 2.

**Para sempre que:** pedir senha, código, 2FA, CAPTCHA, pagamento, assinatura, ou aparecer pergunta
fora do BANCO-DE-RESPOSTAS. Nunca cria conta nova sem a pessoa aprovar.

**Depois de enviar:** salva o print da confirmação e o e-mail de recebimento na pasta da vaga.
