package com.example.action;

import com.opensymphony.xwork2.ActionSupport;
import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.Statement;
import javax.servlet.http.HttpServletRequest;
import javax.persistence.EntityManager;

public class UserSearchAction extends ActionSupport {

    private Connection conn;
    private EntityManager em;
    private String username;

    // populated by ParametersInterceptor from request param "username"
    public String getUsername() {
        return username;
    }

    public void setUsername(String username) {
        this.username = username;
    }

    public void searchFromField() throws Exception {
        Statement st = conn.createStatement();
        String sql = "SELECT * FROM users WHERE name = '" + getUsername() + "'";
        // ruleid: vygl.java.struts.action-param-sql-injection
        st.executeQuery(sql);
    }

    public void searchFromRequest(HttpServletRequest req) throws Exception {
        String role = req.getParameter("role");
        Statement st = conn.createStatement();
        // ruleid: vygl.java.struts.action-param-sql-injection
        st.execute("SELECT * FROM users WHERE role = '" + role + "'");
    }

    public void prepareFromRequest(HttpServletRequest req) throws Exception {
        String dept = req.getParameter("dept");
        // ruleid: vygl.java.struts.action-param-sql-injection
        PreparedStatement ps = conn.prepareStatement("SELECT * FROM emp WHERE dept = " + dept);
        ps.executeQuery();
    }

    public void searchViaJpa(HttpServletRequest req) throws Exception {
        String role = req.getParameter("role");
        // ruleid: vygl.java.struts.action-param-sql-injection
        em.createNativeQuery("SELECT * FROM users WHERE role = '" + role + "'").getResultList();
    }

    public void searchViaField() throws Exception {
        // ruleid: vygl.java.struts.action-param-sql-injection
        em.createQuery("FROM User u WHERE u.name = '" + getUsername() + "'").getResultList();
    }

    public void safeParameterized() throws Exception {
        // ok: vygl.java.struts.action-param-sql-injection
        PreparedStatement ps = conn.prepareStatement("SELECT * FROM users WHERE name = ?");
        ps.setString(1, getUsername());
        ps.executeQuery();
    }

    // update(tainted, ...) on a receiver that is not a JDBC template (a message digest) is not SQL;
    // a template whose declaration is not visible here is still recognised by its name.
    public void notSql(HttpServletRequest req) throws Exception {
        String v = req.getParameter("v");
        java.security.MessageDigest digest = java.security.MessageDigest.getInstance("SHA-256");
        // ok: vygl.java.struts.action-param-sql-injection
        digest.update(v.getBytes(), 0, 4);
        // ruleid: vygl.java.struts.action-param-sql-injection
        this.auditJdbcTemplate.update("DELETE FROM audit WHERE who = '" + v + "'", 1);
        // Commons DbUtils: QueryRunner.update(sql) is a SQL sink like the Spring template.
        org.apache.commons.dbutils.QueryRunner run = new org.apache.commons.dbutils.QueryRunner();
        // ruleid: vygl.java.struts.action-param-sql-injection
        run.update("DELETE FROM audit WHERE who = '" + v + "'");
    }
}
