package com.example.batch;

import org.hibernate.StatelessSession;
import org.hibernate.query.Query;
import java.util.List;

public class BulkJob {

    private StatelessSession session;

    @SuppressWarnings("unchecked")
    public List<Event> purgeFor(String tenant) {
        // ruleid: vygl.java.hibernate.statelesssession-createquery-injection
        Query<Event> q = session.createQuery("from Event e where e.tenant = '" + tenant + "'");
        return q.list();
    }

    @SuppressWarnings("unchecked")
    public List<Object[]> rawFor(String region) {
        // ruleid: vygl.java.hibernate.statelesssession-createquery-injection
        Query<Object[]> q = session.createNativeQuery("SELECT * FROM events WHERE region = '" + region + "'");
        return q.list();
    }

    @SuppressWarnings("unchecked")
    public List<Event> purgeForSafe(String tenant) {
        // ok: vygl.java.hibernate.statelesssession-createquery-injection
        Query<Event> q = session.createQuery("from Event e where e.tenant = :tenant");
        q.setParameter("tenant", tenant);
        return q.list();
    }

    @SuppressWarnings("unchecked")
    public List<Event> fromEntry(java.util.Map.Entry<String, String> entry) {
        // ok: vygl.java.hibernate.statelesssession-createquery-injection
        Query<Event> q = session.createQuery("from Event e where e.tenant = '" + entry.getValue() + "'");
        return q.list();
    }

    @SuppressWarnings("unchecked")
    public List<Event> purgeById(String idStr) {
        long id = Long.parseLong(idStr);
        // ok: vygl.java.hibernate.statelesssession-createquery-injection
        Query<Event> q = session.createQuery("from Event e where e.id = " + id);
        return q.list();
    }
}
