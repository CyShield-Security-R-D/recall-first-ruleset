package com.example.dao;

import org.hibernate.Session;
import org.hibernate.StatelessSession;
import org.hibernate.query.NativeQuery;
import javax.servlet.http.HttpServletRequest;
import java.util.List;

public class ReportDao {

    private Session session;
    private StatelessSession statelessSession;

    @SuppressWarnings("unchecked")
    public List<Object[]> reportFor(String tenant) {
        // ruleid: vygl.java.hibernate.session-createnativequery-injection
        NativeQuery<Object[]> q = session.createNativeQuery("SELECT * FROM orders WHERE tenant = '" + tenant + "'");
        return q.list();
    }

    @SuppressWarnings("unchecked")
    public List<Object[]> reportFromRequest(HttpServletRequest req) {
        String status = req.getParameter("status");
        String sql = "SELECT * FROM orders WHERE status = '" + status + "'";
        // ruleid: vygl.java.hibernate.session-createnativequery-injection
        NativeQuery<Object[]> q = session.createNativeQuery(sql);
        return q.list();
    }

    @SuppressWarnings("unchecked")
    public List<?> reportWithClass(String tenant) {
        // ruleid: vygl.java.hibernate.session-createnativequery-injection
        return session.createNativeQuery("SELECT * FROM orders WHERE tenant = '" + tenant + "'", Object.class).list();
    }

    @SuppressWarnings("unchecked")
    public List<Object[]> reportStateless(String tenant) {
        // ruleid: vygl.java.hibernate.session-createnativequery-injection
        NativeQuery<Object[]> q = statelessSession.createNativeQuery("SELECT * FROM orders WHERE tenant = '" + tenant + "'");
        return q.list();
    }

    @SuppressWarnings("unchecked")
    public List<Object[]> reportSafe(String tenant) {
        // ok: vygl.java.hibernate.session-createnativequery-injection
        NativeQuery<Object[]> q = session.createNativeQuery(
                "SELECT * FROM orders WHERE tenant = :tenant");
        q.setParameter("tenant", tenant);
        return q.list();
    }

    @SuppressWarnings("unchecked")
    public List<Object[]> fromEntry(java.util.Map.Entry<String, String> entry) {
        // ok: vygl.java.hibernate.session-createnativequery-injection
        NativeQuery<Object[]> q = session.createNativeQuery("SELECT * FROM orders WHERE tenant = '" + entry.getValue() + "'");
        return q.list();
    }

    @SuppressWarnings("unchecked")
    public List<Object[]> reportById(String idStr) {
        long id = Long.parseLong(idStr);
        // ok: vygl.java.hibernate.session-createnativequery-injection
        NativeQuery<Object[]> q = session.createNativeQuery("SELECT * FROM orders WHERE id = " + id);
        return q.list();
    }
}
