import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.SQLException;
import java.util.Properties;

// Connection helper for a library-loans back office: the main catalogue database, a
// read-only archive, and a nightly statistics job.
public class LoanDatabaseConnector {

    private static final String CATALOGUE_URL = "jdbc:postgresql://db.example.test:5432/catalogue";
    private static final String STATS_PASSPHRASE = "example-not-a-secret";

    private final SecretSource secrets;

    public LoanDatabaseConnector(SecretSource secrets) {
        this.secrets = secrets;
    }

    public Connection openCatalogue() throws SQLException {
        // ruleid: vygl.java.password.constantdbpassword
        return DriverManager.getConnection(CATALOGUE_URL, "loans_app", "example-not-a-secret");
    }

    public Connection openArchive(String archiveUser) throws SQLException {
        String archiveUrl = "jdbc:mysql://archive.db.example.test:3306/loan_history";
        // ruleid: vygl.java.password.constantdbpassword
        Connection archive = DriverManager.getConnection(archiveUrl, archiveUser, "placeholder-pass-123");
        archive.setReadOnly(true);
        return archive;
    }

    public Connection openStatistics() throws SQLException {
        // ruleid: vygl.java.password.constantdbpassword
        return DriverManager.getConnection(CATALOGUE_URL, "stats_job", STATS_PASSPHRASE);
    }

    public Connection openFromEnvironment() throws SQLException {
        String dbPassword = System.getenv("CATALOGUE_DB_PASSWORD");
        // ok: vygl.java.password.constantdbpassword
        return DriverManager.getConnection(CATALOGUE_URL, "loans_app", dbPassword);
    }

    public Connection openFromVault() throws SQLException {
        // ok: vygl.java.password.constantdbpassword
        return DriverManager.getConnection(CATALOGUE_URL, "loans_app", secrets.read("catalogue/loans_app"));
    }

    public Connection openWithProperties(Properties loadedFromConfig) throws SQLException {
        // ok: vygl.java.password.constantdbpassword
        return DriverManager.getConnection(CATALOGUE_URL, loadedFromConfig);
    }

    public Connection openScratchDatabase() throws SQLException {
        // An empty password is covered by the separate empty-password rule.
        // ok: vygl.java.password.constantdbpassword
        return DriverManager.getConnection("jdbc:h2:mem:loans_scratch", "sa", "");
    }

    // A password written into the JDBC URL itself goes unnoticed.
    public Connection openReportingReplica() throws SQLException {
        // todoruleid: vygl.java.password.constantdbpassword
        return DriverManager.getConnection("jdbc:mysql://replica.db.example.test/loans?user=report&password=example-not-a-secret");
    }

    interface SecretSource {
        String read(String path);
    }
}
