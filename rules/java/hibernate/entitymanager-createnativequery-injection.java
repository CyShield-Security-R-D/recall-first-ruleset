package com.example.repo;

import javax.persistence.EntityManager;
import javax.persistence.Query;
import javax.servlet.http.HttpServletRequest;
import java.util.List;

public class InvoiceRepository {

    private EntityManager em;

    @SuppressWarnings("unchecked")
    public List<Object[]> byCustomer(String customerId) {
        // ruleid: vygl.java.hibernate.entitymanager-createnativequery-injection
        Query q = em.createNativeQuery("SELECT * FROM invoices WHERE customer_id = " + customerId);
        return q.getResultList();
    }

    @SuppressWarnings("unchecked")
    public List<Object[]> fromRequest(HttpServletRequest req) {
        String month = req.getParameter("month");
        String sql = "SELECT * FROM invoices WHERE month = '" + month + "'";
        // ruleid: vygl.java.hibernate.entitymanager-createnativequery-injection
        Query q = em.createNativeQuery(sql);
        return q.getResultList();
    }

    @SuppressWarnings("unchecked")
    public List<Object[]> byCustomerSafe(String customerId) {
        // ok: vygl.java.hibernate.entitymanager-createnativequery-injection
        Query q = em.createNativeQuery("SELECT * FROM invoices WHERE customer_id = ?1");
        q.setParameter(1, customerId);
        return q.getResultList();
    }
}
