package com.example.dao;

import org.hibernate.Session;
import org.hibernate.SQLQuery;
import javax.servlet.http.HttpServletRequest;
import java.util.List;

public class LegacyDao {

    private Session session;

    @SuppressWarnings({"unchecked", "deprecation"})
    public List<Object[]> lookup(String code) {
        // ruleid: vygl.java.hibernate.session-createsqlquery-injection
        SQLQuery q = session.createSQLQuery("SELECT * FROM items WHERE code = '" + code + "'");
        return q.list();
    }

    @SuppressWarnings({"unchecked", "deprecation"})
    public List<Object[]> lookupFromRequest(HttpServletRequest req) {
        String code = req.getParameter("code");
        // ruleid: vygl.java.hibernate.session-createsqlquery-injection
        SQLQuery q = session.createSQLQuery("SELECT * FROM items WHERE code = '" + code + "'");
        return q.list();
    }

    @SuppressWarnings({"unchecked", "deprecation"})
    public List<Object[]> lookupSafe(String code) {
        // ok: vygl.java.hibernate.session-createsqlquery-injection
        SQLQuery q = session.createSQLQuery("SELECT * FROM items WHERE code = :code");
        q.setParameter("code", code);
        return q.list();
    }

    @SuppressWarnings({"unchecked", "deprecation"})
    public List<Object[]> fromEntry(java.util.Map.Entry<String, String> entry) {
        // ok: vygl.java.hibernate.session-createsqlquery-injection
        SQLQuery q = session.createSQLQuery("SELECT * FROM items WHERE code = '" + entry.getValue() + "'");
        return q.list();
    }

    @SuppressWarnings({"unchecked", "deprecation"})
    public List<Object[]> lookupById(String idStr) {
        int id = Integer.parseInt(idStr);
        // ok: vygl.java.hibernate.session-createsqlquery-injection
        SQLQuery q = session.createSQLQuery("SELECT * FROM items WHERE id = " + id);
        return q.list();
    }
}
