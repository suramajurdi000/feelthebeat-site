# feelthebeat-site

Site oficial do Feel the Beat Global e páginas dos eventos e expedições.

## Estrutura

- `site/` — páginas publicadas no Cloudflare Pages (feelthebeatglobal.com.br)
  - `site/grecia/` — Feel the Beat Greece Expedition (página de leads)
  - `site/grecia/clientes/` — página para clientes, com valores e link de 7 dias
  - `site/grecia/proposta/` — proposta individual
  - `site/racketclubsp/` — Feel the Beat Race x Racket Club (28/02/2027), exportado da página do Claude pelo botão "Exportar site"; a ficha envia para o Netlify feelthebeat-racket (formulário inscricao-racket)
- `fichas/` — fichas publicadas no Netlify (Netlify Forms)
  - `fichas/index.html` — ficha de inscrição (contrato e pagamento) → inscricao.feelthebeatglobal.com.br
  - `fichas/participante/` — dados do participante → inscricao.feelthebeatglobal.com.br/participante
  - `fichas/formularios-netlify.html` — registro do formulário de contato da página de leads

## Publicação

- Cloudflare Pages: sem comando de build, pasta de saída `site`.
- Netlify: configurado por `netlify.toml` (pasta `fichas`).
