# 📧 Bulk Email Sender — Python

A lightweight Python script that sends the **same email to multiple recipients simultaneously** using multithreading. No third-party libraries required — runs entirely on Python's built-in modules.

---

## ✨ Features

- 🚀 **Simultaneous sending** — uses Python `threading` to send all emails at the same time, not one by one
- 📬 **Unlimited recipients** — works for 10, 50, or more email addresses
- 🔒 **Secure connection** — uses TLS encryption via SMTP
- ✅ **Live status output** — shows success or failure for each recipient in real time
- 🧱 **Zero dependencies** — only uses Python built-in libraries (`smtplib`, `threading`, `email`)

---

## 📁 File Structure

```
bulk-email-sender/
│
└── bulk_email_sender.py       # Main script
└── README.md                  # Documentation
```

---

## ⚙️ Requirements

- Python 3.x (download from [python.org](https://www.python.org))
- A Gmail account with **2-Step Verification** enabled
- A **Gmail App Password** (not your regular Gmail password)

> No `pip install` needed. Everything used is built into Python.

---

## 🔑 Setting Up Gmail App Password

Google blocks regular passwords for scripts. You need to generate an **App Password** once:

1. Go to [myaccount.google.com/apppasswords](https://myaccount.google.com/apppasswords)
2. Sign in and verify your identity
3. In the **App name** field, type anything (e.g. `BulkEmailScript`)
4. Click **Create**
5. Copy the **16-character password** shown — Google only displays it once
6. Paste it into the script as `SENDER_PASSWORD` (without spaces)

> ⚠️ If you don't see the App Passwords option, go to [myaccount.google.com/security](https://myaccount.google.com/security) and enable **2-Step Verification** first.

---

## 🚀 Usage

### 1. Clone the repository

```bash
git clone https://github.com/your-username/bulk-email-sender.git
cd bulk-email-sender
```

### 2. Open `bulk_email_sender.py` and fill in your details

```python
# Your Gmail address
SENDER_EMAIL    = "your_email@gmail.com"

# Your Gmail App Password (NOT your regular password)
SENDER_PASSWORD = "abcdefghijklmnop"

# List of recipient email addresses
RECIPIENTS = [
    "recipient1@example.com",
    "recipient2@example.com",
    "recipient3@example.com",
    # ... add as many as you need
]

# Email subject and body
SUBJECT = "Your Subject Here"

BODY = """
Hello,

Your message goes here.

Best regards,
Your Name
"""
```

### 3. Run the script

```bash
python bulk_email_sender.py
```

### 4. See live output

```
📧 Sending email to 10 recipients simultaneously...

  ✅ Sent to: recipient1@example.com
  ✅ Sent to: recipient2@example.com
  ✅ Sent to: recipient3@example.com
  ...

✅ Done! All emails processed.
```

---

## 🛠️ How It Works

```
Start
  │
  ├── For each recipient → create a Thread
  │         │
  │         └── Thread: connect to Gmail SMTP
  │                     login with App Password
  │                     send email
  │                     print ✅ or ❌
  │
  ├── Start all threads simultaneously
  │
  └── Wait for all threads to finish → Done
```

Each recipient gets their own thread, meaning all emails are sent at the **exact same time** instead of sequentially. For 10 recipients, this is ~10x faster than a simple loop.

---

## 📮 Supported Email Providers

The script uses Gmail by default. To use a different provider, change the SMTP settings:

| Provider | SMTP Server | Port |
|---|---|---|
| **Gmail** | `smtp.gmail.com` | `587` |
| **Outlook / Hotmail** | `smtp.office365.com` | `587` |
| **Yahoo Mail** | `smtp.mail.yahoo.com` | `587` |

Update these two lines in the script:

```python
SMTP_SERVER = "smtp.office365.com"   # change to your provider
SMTP_PORT   = 587
```

---

## ⚠️ Important Notes

- **Never hardcode your App Password** in public repositories. Use environment variables or a `.env` file for production use.
- Gmail may flag bulk sending as spam if emails are sent too frequently. Use responsibly.
- This script is intended for **personal and educational use**.

---

## 🔐 Keeping Your Password Safe (Recommended)

Instead of writing your password directly in the script, use environment variables:

```python
import os

SENDER_EMAIL    = os.environ.get("EMAIL_ADDRESS")
SENDER_PASSWORD = os.environ.get("EMAIL_APP_PASSWORD")
```

Then set them in your terminal before running:

```bash
# Mac / Linux
export EMAIL_ADDRESS="your_email@gmail.com"
export EMAIL_APP_PASSWORD="abcdefghijklmnop"

# Windows (Command Prompt)
set EMAIL_ADDRESS=your_email@gmail.com
set EMAIL_APP_PASSWORD=abcdefghijklmnop
```

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

## 🙋 Author

Made with ❤️ using Python's built-in libraries — no dependencies, no fuss.
