package com.example.dao;

import org.hibernate.Session;
import org.hibernate.query.Query;
import java.util.Collection;
import java.util.List;

public class OrderItemDao {

    private Session session;

    @SuppressWarnings({"unchecked", "deprecation"})
    public List<Item> filterItems(Collection<Item> items, String status) {
        // ruleid: vygl.java.hibernate.session-createfilter-injection
        Query<Item> q = session.createFilter(items, "where this.status = '" + status + "'");
        return q.list();
    }

    @SuppressWarnings({"unchecked", "deprecation"})
    public List<Item> filterItemsSafe(Collection<Item> items, String status) {
        // ok: vygl.java.hibernate.session-createfilter-injection
        Query<Item> q = session.createFilter(items, "where this.status = :status");
        q.setParameter("status", status);
        return q.list();
    }

    @SuppressWarnings({"unchecked", "deprecation"})
    public List<Item> fromEntry(Collection<Item> items, java.util.Map.Entry<String, String> entry) {
        // ok: vygl.java.hibernate.session-createfilter-injection
        Query<Item> q = session.createFilter(items, "where this.status = '" + entry.getValue() + "'");
        return q.list();
    }

    @SuppressWarnings({"unchecked", "deprecation"})
    public List<Item> filterByRank(Collection<Item> items, String rankStr) {
        int rank = Integer.parseInt(rankStr);
        // ok: vygl.java.hibernate.session-createfilter-injection
        Query<Item> q = session.createFilter(items, "where this.rank = " + rank);
        return q.list();
    }
}
