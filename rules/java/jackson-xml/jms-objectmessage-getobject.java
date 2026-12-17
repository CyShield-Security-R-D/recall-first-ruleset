package jacksonxml;

import javax.jms.JMSException;
import javax.jms.Message;
import javax.jms.ObjectMessage;
import javax.jms.TextMessage;

public class JmsObjectmessageGetobject {

    public Object onMessage(ObjectMessage message) throws JMSException {
        // ruleid: vygl.java.jackson-xml.jms-objectmessage-getobject
        return message.getObject();
    }

    public Object onMessageCast(Message message) throws JMSException {
        ObjectMessage om = (ObjectMessage) message;
        // ruleid: vygl.java.jackson-xml.jms-objectmessage-getobject
        return om.getObject();
    }

    public Object onJakarta(jakarta.jms.ObjectMessage message) throws jakarta.jms.JMSException {
        // ruleid: vygl.java.jackson-xml.jms-objectmessage-getobject
        return message.getObject();
    }

    // A text payload (JSON) is not native deserialization.
    public String onText(TextMessage message) throws JMSException {
        // ok: vygl.java.jackson-xml.jms-objectmessage-getobject
        return message.getText();
    }
}
