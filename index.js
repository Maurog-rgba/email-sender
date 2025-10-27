const { sendMail } = require("./mailer");
require("dotenv").config();

(async () => {
  try {
    const info = await sendMail({
      to: process.env.MAIL_TO,
      subject: "Hello from Nodemailer + EJS",
      template: "email-saude-adesao",
      context: {
        name: process.env.TEST_NAME || "Amigo",
        message:
          "Este é um email de teste enviado via Mailtrap usando Nodemailer + EJS.",
      },
    });

    console.log("Email enviado. MessageId:", info.messageId || info);
  } catch (err) {
    console.error("Erro ao enviar e-mail:", err);
    process.exit(1);
  }
})();
