package com.example.dao;

import org.hibernate.Criteria;
import org.hibernate.Session;
import org.hibernate.criterion.Restrictions;
import org.hibernate.type.StandardBasicTypes;
import java.util.List;

public class ProductCriteriaDao {

    private Session session;

    @SuppressWarnings({"unchecked", "deprecation"})
    public List<Product> byCategory(String category) {
        Criteria c = session.createCriteria(Product.class);
        // ruleid: vygl.java.hibernate.criteria-sqlrestriction-injection
        c.add(Restrictions.sqlRestriction("category = '" + category + "'"));
        return c.list();
    }

    @SuppressWarnings({"unchecked", "deprecation"})
    public List<Product> byCategoryTyped(String category) {
        Criteria c = session.createCriteria(Product.class);
        // ruleid: vygl.java.hibernate.criteria-sqlrestriction-injection
        c.add(Restrictions.sqlRestriction("category = '" + category + "' AND x = ?", "y", StandardBasicTypes.STRING));
        return c.list();
    }

    @SuppressWarnings({"unchecked", "deprecation"})
    public List<Product> bySkuPlaceholder(String sku) {
        Criteria c = session.createCriteria(Product.class);
        // ok: vygl.java.hibernate.criteria-sqlrestriction-injection
        c.add(Restrictions.sqlRestriction("sku = ?", sku, StandardBasicTypes.STRING));
        return c.list();
    }

    @SuppressWarnings({"unchecked", "deprecation"})
    public List<Product> bySkuTyped(String sku) {
        Criteria c = session.createCriteria(Product.class);
        // ok: vygl.java.hibernate.criteria-sqlrestriction-injection
        c.add(Restrictions.eq("sku", sku));
        return c.list();
    }

    @SuppressWarnings({"unchecked", "deprecation"})
    public List<Product> fromEntry(java.util.Map.Entry<String, String> entry) {
        Criteria c = session.createCriteria(Product.class);
        // ok: vygl.java.hibernate.criteria-sqlrestriction-injection
        c.add(Restrictions.sqlRestriction("category = '" + entry.getValue() + "'"));
        return c.list();
    }

    @SuppressWarnings({"unchecked", "deprecation"})
    public List<Product> byRank(String rankStr) {
        int rank = Integer.parseInt(rankStr);
        Criteria c = session.createCriteria(Product.class);
        // ok: vygl.java.hibernate.criteria-sqlrestriction-injection
        c.add(Restrictions.sqlRestriction("rank = " + rank));
        return c.list();
    }
}
