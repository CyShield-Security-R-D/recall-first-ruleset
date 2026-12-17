package fixtures.feedback;

import javax.mail.Session;
import javax.mail.internet.MimeMessage;

public class SurveyReplyMailer {

    private final Session mailSession;

    public SurveyReplyMailer(Session mailSession) {
        this.mailSession = mailSession;
    }

    // Header values taken as-is from the survey form: CR/LF can smuggle extra headers.
    public MimeMessage acknowledge(String topic, SurveyForm form) throws Exception {
        MimeMessage ack = new MimeMessage(mailSession);
        // ruleid: vygl.java.smtp.smtpclient
        ack.setSubject(topic);
        // ruleid: vygl.java.smtp.smtpclient
        ack.addHeader("X-Survey-Campaign", form.getCampaign());
        // ruleid: vygl.java.smtp.smtpclient
        ack.setSubject("Thanks, " + form.getRespondentName());
        ack.setText("We received your answers.");
        return ack;
    }

    public MimeMessage forward(String attachmentLabel) throws Exception {
        MimeMessage copy = new MimeMessage(mailSession);
        // ruleid: vygl.java.smtp.smtpclient
        copy.setDescription(attachmentLabel);
        return copy;
    }

    // Fixed header text, and a value passed through a line-break stripper.
    public MimeMessage weeklyDigest(String topic) throws Exception {
        MimeMessage digest = new MimeMessage(mailSession);
        // ok: vygl.java.smtp.smtpclient
        digest.setSubject("Weekly survey digest");
        // ok: vygl.java.smtp.smtpclient
        digest.addHeader("X-Mailer", "survey-digest/2");
        // ok: vygl.java.smtp.smtpclient
        digest.setSubject(stripLineBreaks(topic));
        // ok: vygl.java.smtp.smtpclient
        digest.setText(topic);
        return digest;
    }

    private static String stripLineBreaks(String raw) {
        return raw.replace("\r", "").replace("\n", "");
    }

    interface SurveyForm { String getCampaign(); String getRespondentName(); }
}
