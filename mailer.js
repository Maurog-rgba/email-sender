const nodemailer = require("nodemailer");
const ejs = require("ejs");
const path = require("path");
const util = require("util");
require("dotenv").config();

const renderFile = util.promisify(ejs.renderFile);

const transporter = nodemailer.createTransport({
  host: process.env.MAIL_HOST,
  port: Number(process.env.MAIL_PORT) || 587,
  secure: process.env.MAIL_SECURE === "true",
  auth: {
    user: process.env.MAIL_USER,
    pass: process.env.MAIL_PASS,
  },
});

function normalizeRecipients(value) {
  if (!value) return value;
  if (Array.isArray(value))
    return value.map((v) => String(v).trim()).filter(Boolean);
  if (typeof value === "string") {
    // split by comma or semicolon, allow quoted lists
    const parts = value
      .split(/[,;]+/)
      .map((s) => s.trim())
      .filter(Boolean);
    return parts.length === 1 ? parts[0] : parts;
  }
  return value;
}

async function sendMail({
  to,
  subject = "No subject",
  template = "email",
  context = {},
} = {}) {
  const rawTo = to || process.env.MAIL_TO;
  const toField = normalizeRecipients(rawTo);

  const templatePath = path.resolve(__dirname, "templates", `${template}.ejs`);
  const html = await renderFile(templatePath, context);

  const info = await transporter.sendMail({
    from: process.env.MAIL_FROM,
    to: toField,
    subject,
    html,
  });

  return info;
}

module.exports = { sendMail };
