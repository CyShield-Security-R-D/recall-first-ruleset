package fixtures.notify;

import org.apache.commons.mail.HtmlEmail;
import org.apache.commons.mail.SimpleEmail;

public class ShiftReminderMailer {

    // Plain connection, nothing is encrypted or verified.
    public void sendPlain(String recipient) throws Exception {
        // ruleid: vygl.java.smtp.insecuresmtp
        SimpleEmail reminder = new SimpleEmail();
        reminder.setHostName("relay.rota.test");
        reminder.setSmtpPort(25);
        reminder.addTo(recipient);
        reminder.setMsg("Your shift starts at 07:00.");
        reminder.send();
    }

    // TLS is requested but the server certificate is never matched against the host.
    public void sendWithoutIdentityCheck(String recipient) throws Exception {
        // ruleid: vygl.java.smtp.insecuresmtp
        HtmlEmail roster = new HtmlEmail();
        roster.setHostName("relay.rota.test");
        roster.setSSLOnConnect(true);
        roster.addTo(recipient);
        roster.setHtmlMsg("<p>Roster attached</p>");
        roster.send();
    }

    // Both protections switched on.
    public void sendVerified(String recipient) throws Exception {
        // ok: vygl.java.smtp.insecuresmtp
        SimpleEmail reminder = new SimpleEmail();
        reminder.setHostName("relay.rota.test");
        reminder.addTo(recipient);
        reminder.setMsg("Your shift starts at 07:00.");
        reminder.setSSLOnConnect(true);
        reminder.setSSLCheckServerIdentity(true);
        reminder.send();
    }

    // Same two calls in the opposite order.
    public void sendVerifiedHtml(String recipient) throws Exception {
        // ok: vygl.java.smtp.insecuresmtp
        HtmlEmail roster = new HtmlEmail();
        roster.setSSLCheckServerIdentity(true);
        roster.setSSLOnConnect(true);
        roster.setHostName("relay.rota.test");
        roster.addTo(recipient);
        roster.send();
    }
}
