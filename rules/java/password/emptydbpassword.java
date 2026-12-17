import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.SQLException;
import java.util.Properties;

// Database access for a community sports-club membership tool, including a local
// fixtures loader and a read-only reporting user.
public class ClubRosterDatabase {

    private static final String ROSTER_URL = "jdbc:postgresql://db.example.test:5432/roster";
    private static final String NO_PASSWORD = "";

    public Connection openFixturesDatabase() throws SQLException {
        // ruleid: vygl.java.password.emptydbpassword
        return DriverManager.getConnection("jdbc:h2:mem:club_fixtures", "sa", "");
    }

    public Connection openReadOnly(String reportingUser) throws SQLException {
        // ruleid: vygl.java.password.emptydbpassword
        Connection reports = DriverManager.getConnection(ROSTER_URL, reportingUser, "");
        reports.setReadOnly(true);
        return reports;
    }

    public Connection openGuestAccount() throws SQLException {
        // ruleid: vygl.java.password.emptydbpassword
        return DriverManager.getConnection(ROSTER_URL, "guest", NO_PASSWORD);
    }

    public Connection openFromEnvironment() throws SQLException {
        String rosterPassword = System.getenv("ROSTER_DB_PASSWORD");
        // ok: vygl.java.password.emptydbpassword
        return DriverManager.getConnection(ROSTER_URL, "roster_app", rosterPassword);
    }

    public Connection openWithSettings(Properties settings) throws SQLException {
        // ok: vygl.java.password.emptydbpassword
        return DriverManager.getConnection(ROSTER_URL, settings.getProperty("db.user"), settings.getProperty("db.password"));
    }

    public Connection openWithPasswordChars(char[] typedAtStartup) throws SQLException {
        // ok: vygl.java.password.emptydbpassword
        return DriverManager.getConnection(ROSTER_URL, "roster_admin", new String(typedAtStartup));
    }

    // A null password means the same thing to the driver (no password sent) but is not matched.
    public Connection openLegacyImport() throws SQLException {
        // todoruleid: vygl.java.password.emptydbpassword
        return DriverManager.getConnection(ROSTER_URL, "import_job", null);
    }
}
