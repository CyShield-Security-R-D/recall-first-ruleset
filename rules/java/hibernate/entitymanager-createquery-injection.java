package com.example.repo;

import javax.persistence.EntityManager;
import javax.persistence.TypedQuery;
import javax.persistence.StoredProcedureQuery;
import javax.servlet.http.HttpServletRequest;
import org.springframework.web.bind.annotation.RequestParam;
import java.util.List;

public class AccountRepository {

    private EntityManager em;

    public List<Account> findByOwner(String owner) {
        // ruleid: vygl.java.hibernate.entitymanager-createquery-injection
        TypedQuery<Account> q = em.createQuery("SELECT a FROM Account a WHERE a.owner = '" + owner + "'", Account.class);
        return q.getResultList();
    }

    public List<Account> findFromRequest(HttpServletRequest req) {
        String type = req.getParameter("type");
        // ruleid: vygl.java.hibernate.entitymanager-createquery-injection
        TypedQuery<Account> q = em.createQuery("SELECT a FROM Account a WHERE a.type = '" + type + "'", Account.class);
        return q.getResultList();
    }

    public StoredProcedureQuery callProc(String proc) {
        // ruleid: vygl.java.hibernate.entitymanager-createquery-injection
        return em.createStoredProcedureQuery("call_" + proc);
    }

    public List<?> namedQueryDynamic(String name) {
        // ruleid: vygl.java.hibernate.entitymanager-createquery-injection
        return em.createNamedQuery("Account." + name).getResultList();
    }

    public List<?> fromAnno(@RequestParam String owner) {
        // ruleid: vygl.java.hibernate.entitymanager-createquery-injection
        return em.createQuery("SELECT a FROM Account a WHERE a.owner = '" + owner + "'").getResultList();
    }

    public List<Account> findByOwnerSafe(String owner) {
        // ok: vygl.java.hibernate.entitymanager-createquery-injection
        TypedQuery<Account> q = em.createQuery("SELECT a FROM Account a WHERE a.owner = :owner", Account.class);
        q.setParameter("owner", owner);
        return q.getResultList();
    }

    public List<Account> fromEntry(java.util.Map.Entry<String, String> entry) {
        // ok: vygl.java.hibernate.entitymanager-createquery-injection
        return em.createQuery("SELECT a FROM Account a WHERE a.owner = '" + entry.getValue() + "'").getResultList();
    }

    public List<Account> findById(String idStr) {
        long id = Long.parseLong(idStr);
        // ok: vygl.java.hibernate.entitymanager-createquery-injection
        return em.createQuery("SELECT a FROM Account a WHERE a.id = " + id).getResultList();
    }
}
