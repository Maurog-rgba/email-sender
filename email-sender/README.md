# Email sender (Nodemailer + EJS)

Projeto simples em Node.js que envia um template EJS por e-mail usando Nodemailer. Para testes locais com Mailtrap

Configuração rápida

1. Copie `.env.example` para `.env` e preencha as credenciais (use Mailtrap para testes):

```
MAIL_HOST=smtp.mailtrap.io
MAIL_PORT=2525
MAIL_USER=YOUR_MAILTRAP_USER
MAIL_PASS=YOUR_MAILTRAP_PASS
MAIL_FROM="Seu Nome <from@example.com>"
MAIL_TO=destino@example.com

Você pode enviar para múltiplos destinatários definindo `MAIL_TO` com vários endereços separados por vírgula ou ponto-e-vírgula:

```

# Exemplo com múltiplos destinatários (vírgula ou ponto-e-vírgula ambos funcionam):

MAIL_TO="one@example.com,two@example.com"

# ou

MAIL_TO="one@example.com; two@example.com"

```

```

2. Instale dependências:

```bash
npm install
```

3. Envie um e-mail de teste:

```bash
npm run send:test
```

Arquivos principais

- `mailer.js` — cria o transporter e expõe `sendMail` que renderiza um template EJS e envia o e-mail.
- `templates/email.ejs` — template de exemplo.
- `index.js` — executável de teste que envia um e-mail usando variáveis do `.env`.

Observações

- Para testes locais recomendo usar Mailtrap (https://mailtrap.io).
- Não comite seu `.env` em repositórios públicos.
