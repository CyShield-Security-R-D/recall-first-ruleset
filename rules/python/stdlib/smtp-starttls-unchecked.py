import imaplib
import smtplib


def send_no_tls(user, pw, msg):
    # ruleid: vygl.python.stdlib.smtp-starttls-unchecked
    s = smtplib.SMTP("mail.example.com", 587)
    s.login(user, pw)
    s.sendmail("from@x", ["to@y"], msg)
    s.quit()


def imap_no_tls(user, pw):
    # ruleid: vygl.python.stdlib.smtp-starttls-unchecked
    m = imaplib.IMAP4("mail.example.com")
    m.login(user, pw)
    return m


def send_with_starttls(user, pw, msg):
    # ok: vygl.python.stdlib.smtp-starttls-unchecked
    s = smtplib.SMTP("mail.example.com", 587)
    s.starttls()
    s.login(user, pw)
    s.sendmail("from@x", ["to@y"], msg)
    s.quit()


def send_implicit_tls(user, pw, msg):
    # ok: vygl.python.stdlib.smtp-starttls-unchecked
    s = smtplib.SMTP_SSL("mail.example.com", 465)
    s.login(user, pw)
    s.sendmail("from@x", ["to@y"], msg)
    s.quit()
