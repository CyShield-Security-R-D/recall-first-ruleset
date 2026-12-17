package com.example.dao;

import org.hibernate.Session;
import org.hibernate.SharedSessionContract;
import org.hibernate.query.Query;
import javax.servlet.http.HttpServletRequest;
import org.springframework.web.bind.annotation.RequestParam;
import java.util.List;

public class UserDao {

    private Session session;
    private SharedSessionContract sharedSession;

    @SuppressWarnings("unchecked")
    public List<User> searchByName(String name) {
        // ruleid: vygl.java.hibernate.session-createquery-hql-injection
        Query<User> q = session.createQuery("from User u where u.name = '" + name + "'");
        return q.list();
    }

    @SuppressWarnings("unchecked")
    public List<User> searchFromRequest(HttpServletRequest req) {
        String role = req.getParameter("role");
        StringBuilder hql = new StringBuilder("from User u where u.role = '");
        hql.append(role).append("'");
        // ruleid: vygl.java.hibernate.session-createquery-hql-injection
        Query<User> q = session.createQuery(hql.toString());
        return q.list();
    }

    @SuppressWarnings("unchecked")
    public List<?> searchShared(String name) {
        // ruleid: vygl.java.hibernate.session-createquery-hql-injection
        Query<?> q = sharedSession.createQuery("from User u where u.name = '" + name + "'");
        return q.list();
    }

    @SuppressWarnings("unchecked")
    public List<?> searchAnno(@RequestParam String name) {
        // ruleid: vygl.java.hibernate.session-createquery-hql-injection
        Query<?> q = session.createQuery("from User u where u.name = '" + name + "'");
        return q.list();
    }

    @SuppressWarnings("unchecked")
    public List<User> searchByNameSafe(String name) {
        // ok: vygl.java.hibernate.session-createquery-hql-injection
        Query<User> q = session.createQuery("from User u where u.name = :name");
        q.setParameter("name", name);
        return q.list();
    }

    @SuppressWarnings("unchecked")
    public List<User> listAll() {
        // ok: vygl.java.hibernate.session-createquery-hql-injection
        Query<User> q = session.createQuery("from User u order by u.name");
        return q.list();
    }

    @SuppressWarnings("unchecked")
    public List<User> fromEntry(java.util.Map.Entry<String, String> entry) {
        // ok: vygl.java.hibernate.session-createquery-hql-injection
        Query<User> q = session.createQuery("from User u where u.name = '" + entry.getValue() + "'");
        return q.list();
    }

    @SuppressWarnings("unchecked")
    public List<User> findById(String idStr) {
        long id = Long.parseLong(idStr);
        // ok: vygl.java.hibernate.session-createquery-hql-injection
        Query<User> q = session.createQuery("from User u where u.id = " + id);
        return q.list();
    }
}
