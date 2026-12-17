package com.example.dao;

import org.hibernate.Criteria;
import org.hibernate.Session;
import org.hibernate.criterion.Projections;
import org.hibernate.type.StandardBasicTypes;
import org.hibernate.type.Type;
import java.util.List;

public class StatsDao {

    private Session session;

    @SuppressWarnings({"unchecked", "deprecation"})
    public List<Object> totalByColumn(String column) {
        Criteria c = session.createCriteria(Sale.class);
        // ruleid: vygl.java.hibernate.projections-sqlprojection-injection
        c.setProjection(Projections.sqlProjection("sum(" + column + ") as total", new String[]{"total"}, new Type[]{StandardBasicTypes.LONG}));
        return c.list();
    }

    @SuppressWarnings({"unchecked", "deprecation"})
    public List<Object> totalSafe() {
        Criteria c = session.createCriteria(Sale.class);
        // ok: vygl.java.hibernate.projections-sqlprojection-injection
        c.setProjection(Projections.sqlProjection(
                "sum(amount) as total", new String[]{"total"},
                new Type[]{StandardBasicTypes.LONG}));
        return c.list();
    }

    @SuppressWarnings({"unchecked", "deprecation"})
    public List<Object> fromEntry(java.util.Map.Entry<String, String> entry) {
        Criteria c = session.createCriteria(Sale.class);
        // ok: vygl.java.hibernate.projections-sqlprojection-injection
        c.setProjection(Projections.sqlProjection("sum(" + entry.getValue() + ") as total", new String[]{"total"}, new Type[]{StandardBasicTypes.LONG}));
        return c.list();
    }

    @SuppressWarnings({"unchecked", "deprecation"})
    public List<Object> totalById(String idStr) {
        int id = Integer.parseInt(idStr);
        Criteria c = session.createCriteria(Sale.class);
        // ok: vygl.java.hibernate.projections-sqlprojection-injection
        c.setProjection(Projections.sqlProjection("sum(amount) as total, " + id + " as bucket", new String[]{"total", "bucket"}, new Type[]{StandardBasicTypes.LONG, StandardBasicTypes.LONG}));
        return c.list();
    }
}
