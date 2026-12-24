import email
import imaplib
import re
import time


def get_otp(gmail, app_password, sent_to, timeout=90):
    end = time.time() + timeout

    while time.time() < end:
        with imaplib.IMAP4_SSL("imap.gmail.com") as mail:
            mail.login(gmail, app_password)

            for folder in ["INBOX", '"[Gmail]/Spam"']:
                mail.select(folder)
                _, data = mail.search(None, "TO", f'"{sent_to}"')

                for msg_id in reversed(data[0].split()):
                    _, msg_data = mail.fetch(msg_id, "(RFC822)")
                    message = email.message_from_bytes(msg_data[0][1])

                    for part in message.walk():
                        if part.get_content_type() in ("text/plain", "text/html"):
                            text = part.get_payload(decode=True).decode(errors="ignore")
                            text = re.sub(r"<style.*?</style>|<[^>]+>", " ", text, flags=re.S)
                            match = re.search(r"(?<![#\d])\d{6}(?!\d)", text)
                            if match:
                                return match.group()

        time.sleep(5)

    raise TimeoutError("OTP email did not arrive")