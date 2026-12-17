package fixtures.clinic;

import org.jboss.seam.annotations.Logger;
import org.jboss.seam.annotations.Name;
import org.jboss.seam.log.Log;

@Name("appointmentBooker")
public class AppointmentBooker {

    @Logger
    private Log seamLog;

    private org.apache.commons.logging.Log plainLog;

    // Seam evaluates EL in the message template, so concatenated input is dangerous.
    public void book(String patientName, String slot) {
        // ruleid: vygl.java.logging.seam-log-injection
        seamLog.info("Booking requested by " + patientName);
        // ruleid: vygl.java.logging.seam-log-injection
        seamLog.warn("Slot " + slot + " is nearly full");
    }

    public void cancel(String reason) {
        // ruleid: vygl.java.logging.seam-log-injection
        seamLog.error("Cancellation failed, reason given: " + reason);
    }

    // Positional placeholders keep user data out of the template.
    public void reschedule(String patientName, String slot) {
        // ok: vygl.java.logging.seam-log-injection
        seamLog.info("Rescheduling #0 to #1", patientName, slot);
        // ok: vygl.java.logging.seam-log-injection
        seamLog.debug("Reschedule flow entered");
    }

    // A different logging facade does not interpret expressions.
    public void remind(String patientName) {
        // ok: vygl.java.logging.seam-log-injection
        plainLog.info("Reminder queued for " + patientName);
    }
}
