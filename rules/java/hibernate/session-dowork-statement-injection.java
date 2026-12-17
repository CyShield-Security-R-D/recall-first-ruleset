package com.example.dao;

import org.hibernate.Session;
import org.hibernate.jdbc.Work;
import javax.servlet.http.HttpServletRequest;
import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.SQLException;
import java.sql.Statement;

public class AuditDao {

    private Session session;

    public void purge(final HttpServletRequest req) {
        session.doWork(new Work() {
            @Override
            public void execute(Connection conn) throws SQLException {
                String tenant = req.getParameter("tenant");
                Statement st = conn.createStatement();
                // ruleid: vygl.java.hibernate.session-dowork-statement-injection
                st.executeUpdate("DELETE FROM audit WHERE tenant = '" + tenant + "'");
            }
        });
    }

    public void purgeLarge(final HttpServletRequest req) {
        session.doWork(new Work() {
            @Override
            public void execute(Connection conn) throws SQLException {
                String tenant = req.getParameter("tenant");
                Statement st = conn.createStatement();
                // ruleid: vygl.java.hibernate.session-dowork-statement-injection
                st.executeLargeUpdate("DELETE FROM audit WHERE tenant = '" + tenant + "'");
            }
        });
    }

    public void purgePrepared(final HttpServletRequest req) {
        session.doWork(new Work() {
            @Override
            public void execute(Connection conn) throws SQLException {
                String tenant = req.getParameter("tenant");
                // ruleid: vygl.java.hibernate.session-dowork-statement-injection
                PreparedStatement ps = conn.prepareStatement("DELETE FROM audit WHERE tenant = '" + tenant + "'");
                ps.executeUpdate();
            }
        });
    }

    public void purgeSafe(final HttpServletRequest req) {
        session.doWork(new Work() {
            @Override
            public void execute(Connection conn) throws SQLException {
                String tenant = req.getParameter("tenant");
                PreparedStatement ps = conn.prepareStatement("DELETE FROM audit WHERE tenant = ?");
                ps.setString(1, tenant);
                // ok: vygl.java.hibernate.session-dowork-statement-injection
                ps.executeUpdate();
            }
        });
    }

    public void purgeEntry(java.util.Map.Entry<String, String> entry, Connection conn) throws SQLException {
        Statement st = conn.createStatement();
        // ok: vygl.java.hibernate.session-dowork-statement-injection
        st.executeUpdate("DELETE FROM audit WHERE tenant = '" + entry.getValue() + "'");
    }

    public void purgeById(String idStr, Connection conn) throws SQLException {
        long id = Long.parseLong(idStr);
        Statement st = conn.createStatement();
        // ok: vygl.java.hibernate.session-dowork-statement-injection
        st.executeUpdate("DELETE FROM audit WHERE id = " + id);
    }
}
