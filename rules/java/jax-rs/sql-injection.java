package jaxrs;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.Statement;
import javax.persistence.EntityManager;
import javax.ws.rs.GET;
import javax.ws.rs.Path;
import javax.ws.rs.PathParam;
import javax.ws.rs.QueryParam;
import org.springframework.jdbc.core.JdbcTemplate;

@Path("/users")
public class SqlInjection {

    private Connection conn;
    private EntityManager em;
    private JdbcTemplate jdbc;

    @GET
    @Path("/search")
    public ResultSet search(@QueryParam("name") String name) throws Exception {
        Statement stmt = conn.createStatement();
        // ruleid: vygl.java.jax-rs.sql-injection
        return stmt.executeQuery("SELECT * FROM users WHERE name = '" + name + "'");
    }

    @GET
    @Path("/byid/{id}")
    public void byId(@PathParam("id") String id) throws Exception {
        Statement stmt = conn.createStatement();
        // ruleid: vygl.java.jax-rs.sql-injection
        stmt.executeUpdate("DELETE FROM users WHERE id = " + id);
    }

    @GET
    @Path("/prep")
    public void prep(@QueryParam("role") String role) throws Exception {
        // ruleid: vygl.java.jax-rs.sql-injection
        PreparedStatement ps = conn.prepareStatement("SELECT * FROM users WHERE role = '" + role + "'");
        ps.execute();
    }

    @GET
    @Path("/jpa")
    public void jpa(@QueryParam("email") String email) {
        // ruleid: vygl.java.jax-rs.sql-injection
        em.createQuery("FROM User u WHERE u.email = '" + email + "'").getResultList();
    }

    @GET
    @Path("/native")
    public void nativeq(@QueryParam("city") String city) {
        // ruleid: vygl.java.jax-rs.sql-injection
        em.createNativeQuery("SELECT * FROM addr WHERE city = '" + city + "'").getResultList();
    }

    @GET
    @Path("/large")
    public void large(@PathParam("id") String id) throws Exception {
        Statement stmt = conn.createStatement();
        // ruleid: vygl.java.jax-rs.sql-injection
        stmt.executeLargeUpdate("DELETE FROM users WHERE id = " + id);
    }

    @GET
    @Path("/hib-native")
    public void hibNative(@QueryParam("city") String city) {
        // ruleid: vygl.java.jax-rs.sql-injection
        em.createNativeQuery("SELECT * FROM addr WHERE city = '" + city + "'");
    }

    @GET
    @Path("/jdbc")
    public void jdbcTpl(@QueryParam("name") String name) {
        // ruleid: vygl.java.jax-rs.sql-injection
        jdbc.queryForList("SELECT * FROM users WHERE name = '" + name + "'");
    }

    @GET
    @Path("/safe-prepared")
    public ResultSet safePrepared(@QueryParam("name") String name) throws Exception {
        PreparedStatement ps = conn.prepareStatement("SELECT * FROM users WHERE name = ?");
        ps.setString(1, name);
        // ok: vygl.java.jax-rs.sql-injection
        return ps.executeQuery();
    }

    @GET
    @Path("/safe-bind")
    public void safeBind(@QueryParam("email") String email) {
        // ok: vygl.java.jax-rs.sql-injection
        em.createQuery("FROM User u WHERE u.email = :email").setParameter("email", email).getResultList();
    }

    @GET
    @Path("/safe-int")
    public void safeInt(@PathParam("id") String id) throws Exception {
        PreparedStatement ps = conn.prepareStatement("DELETE FROM users WHERE id = ?");
        ps.setInt(1, Integer.parseInt(id));
        // ok: vygl.java.jax-rs.sql-injection
        ps.executeUpdate();
    }

    // Not a handler parameter: a plain String argument of a private helper is not request data.
    private ResultSet searchUnannotatedHelper(String name) throws Exception {
        Statement stmt = conn.createStatement();
        // ok: vygl.java.jax-rs.sql-injection
        return stmt.executeQuery("SELECT * FROM users WHERE name = '" + name + "'");
    }

    // update(tainted, ...) on a receiver that is not a JDBC template (a message digest) is not SQL;
    // a template whose declaration is not visible here is still recognised by its name.
    @GET
    @Path("/not-sql")
    public void notSql(@QueryParam("v") String v) throws Exception {
        java.security.MessageDigest digest = java.security.MessageDigest.getInstance("SHA-256");
        // ok: vygl.java.jax-rs.sql-injection
        digest.update(v.getBytes(), 0, 4);
        // ruleid: vygl.java.jax-rs.sql-injection
        this.auditJdbcTemplate.update("DELETE FROM audit WHERE who = '" + v + "'", 1);
        // Commons DbUtils: QueryRunner.update(sql) is a SQL sink like the Spring template.
        org.apache.commons.dbutils.QueryRunner run = new org.apache.commons.dbutils.QueryRunner();
        // ruleid: vygl.java.jax-rs.sql-injection
        run.update("DELETE FROM audit WHERE who = '" + v + "'");
    }
}
