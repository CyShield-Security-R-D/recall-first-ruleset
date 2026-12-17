import java.io.IOException;
import java.io.PrintWriter;
import java.sql.SQLException;
import java.util.UUID;
import java.util.logging.Level;
import java.util.logging.Logger;
import javax.servlet.ServletException;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;

// Table reservations for a restaurant group. Several handlers report failures back to the
// browser in different ways.
public class TableReservationServlet extends HttpServlet {

    private static final Logger LOG = Logger.getLogger(TableReservationServlet.class.getName());

    private final ReservationBook book = new ReservationBook();

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        try {
            book.reserve(request.getParameter("table"), request.getParameter("slot"));
        } catch (SQLException dbFailure) {
            // ruleid: vygl.java.servlet-jsp.stacktrace-disclosure-printstacktrace
            dbFailure.printStackTrace(response.getWriter());
        }
    }

    void cancel(HttpServletRequest request, HttpServletResponse response) throws IOException {
        PrintWriter out = response.getWriter();
        try {
            book.cancel(request.getParameter("reservation"));
            out.println("Reservation cancelled.");
        } catch (IllegalStateException refused) {
            // ruleid: vygl.java.servlet-jsp.stacktrace-disclosure-printstacktrace
            out.println("Could not cancel reservation: " + refused.getMessage());
        }
    }

    void availability(HttpServletRequest request, HttpServletResponse response) throws IOException {
        PrintWriter page = response.getWriter();
        try {
            page.write(book.freeTables(request.getParameter("date")));
        } catch (SQLException lookupFailure) {
            // ruleid: vygl.java.servlet-jsp.stacktrace-disclosure-printstacktrace
            page.write(lookupFailure.getMessage());
        }
    }

    void menuPreview(HttpServletRequest request, HttpServletResponse response) throws IOException {
        PrintWriter html = response.getWriter();
        try {
            html.print(book.menuFor(request.getParameter("venue")));
        } catch (RuntimeException broken) {
            // ruleid: vygl.java.servlet-jsp.stacktrace-disclosure-printstacktrace
            html.print("<p class=\"error\">Menu unavailable: " + broken.toString());
        }
    }

    // The exception text is only matched as the last operand of the concatenation; anything
    // appended after it (closing markup, punctuation) hides the leak.
    void openingHours(HttpServletRequest request, HttpServletResponse response) throws IOException {
        PrintWriter html = response.getWriter();
        try {
            html.print(book.menuFor(request.getParameter("venue")));
        } catch (RuntimeException broken) {
            // todoruleid: vygl.java.servlet-jsp.stacktrace-disclosure-printstacktrace
            html.print("<p class=\"error\">" + broken.getMessage() + "</p>");
        }
    }

    void loggedOnly(HttpServletRequest request, HttpServletResponse response) throws IOException {
        try {
            book.reserve(request.getParameter("table"), request.getParameter("slot"));
        } catch (SQLException dbFailure) {
            LOG.log(Level.SEVERE, "reservation insert failed", dbFailure);
            // ok: vygl.java.servlet-jsp.stacktrace-disclosure-printstacktrace
            response.sendError(HttpServletResponse.SC_SERVICE_UNAVAILABLE, "Reservations are temporarily unavailable.");
        }
    }

    void genericMessage(HttpServletRequest request, HttpServletResponse response) throws IOException {
        PrintWriter out = response.getWriter();
        try {
            book.cancel(request.getParameter("reservation"));
        } catch (IllegalStateException refused) {
            String incident = UUID.randomUUID().toString();
            LOG.log(Level.WARNING, "cancel refused, incident " + incident, refused);
            // ok: vygl.java.servlet-jsp.stacktrace-disclosure-printstacktrace
            out.println("We could not cancel this reservation. Reference: " + incident);
        }
    }

    void serverConsole(HttpServletRequest request) {
        try {
            book.cancel(request.getParameter("reservation"));
        } catch (IllegalStateException refused) {
            // ok: vygl.java.servlet-jsp.stacktrace-disclosure-printstacktrace
            refused.printStackTrace();
        }
    }

    // Printing the trace into a writer variable obtained from the response is the most
    // common form, but only the inline response.getWriter() argument is matched.
    void waitlist(HttpServletRequest request, HttpServletResponse response) throws IOException {
        PrintWriter out = response.getWriter();
        try {
            book.reserve(request.getParameter("table"), "waitlist");
        } catch (SQLException dbFailure) {
            // todoruleid: vygl.java.servlet-jsp.stacktrace-disclosure-printstacktrace
            dbFailure.printStackTrace(out);
        }
    }

    // Writing straight to response.getWriter() without a local variable is not matched either.
    void reschedule(HttpServletRequest request, HttpServletResponse response) throws IOException {
        try {
            book.cancel(request.getParameter("reservation"));
        } catch (IllegalStateException refused) {
            // todoruleid: vygl.java.servlet-jsp.stacktrace-disclosure-printstacktrace
            response.getWriter().println("Reschedule failed: " + refused.getMessage());
        }
    }

    // $E is not tied to an exception: a domain object's getMessage() is reported too.
    void venueNotice(HttpServletRequest request, HttpServletResponse response) throws IOException {
        PrintWriter out = response.getWriter();
        VenueNotice notice = book.noticeFor(request.getParameter("venue"));
        // todook: vygl.java.servlet-jsp.stacktrace-disclosure-printstacktrace
        out.println("Today: " + notice.getMessage());
    }

    static class VenueNotice {
        private final String text;

        VenueNotice(String text) {
            this.text = text;
        }

        String getMessage() {
            return text;
        }
    }

    static class ReservationBook {
        void reserve(String table, String slot) throws SQLException {
        }

        void cancel(String reservationId) {
        }

        String freeTables(String date) throws SQLException {
            return "";
        }

        String menuFor(String venue) {
            return "";
        }

        VenueNotice noticeFor(String venue) {
            return new VenueNotice("Terrace closed for maintenance");
        }
    }
}
