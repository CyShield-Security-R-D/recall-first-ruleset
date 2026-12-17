package com.example.jooq;

import org.jooq.DSLContext;
import org.jooq.Result;
import org.jooq.Record;
import org.jooq.Field;
import org.jooq.Table;
import static org.jooq.impl.DSL.sql;
import static org.jooq.impl.DSL.field;
import static org.jooq.impl.DSL.table;
import static org.jooq.impl.DSL.val;
import javax.servlet.http.HttpServletRequest;
import org.springframework.web.bind.annotation.RequestParam;

public class ReportDao {

    private DSLContext create;

    public Result<Record> fetchByName(String name) {
        // ruleid: vygl.java.jooq.dslcontext-plain-sql-injection
        return create.fetch("SELECT * FROM users WHERE name = '" + name + "'");
    }

    public int deleteById(String id) {
        // ruleid: vygl.java.jooq.dslcontext-plain-sql-injection
        return create.execute("DELETE FROM users WHERE id = " + id);
    }

    public Result<Record> fetchFromRequest(HttpServletRequest req) {
        String role = req.getParameter("role");
        // ruleid: vygl.java.jooq.dslcontext-plain-sql-injection
        return create.fetch("SELECT * FROM users WHERE role = '" + role + "'");
    }

    public Field<Object> dynamicField(@RequestParam String col) {
        // ruleid: vygl.java.jooq.dslcontext-plain-sql-injection
        return field(col + " AS c");
    }

    public Table<?> dynamicTable(@RequestParam String tbl) {
        // ruleid: vygl.java.jooq.dslcontext-plain-sql-injection
        return table("schema." + tbl);
    }

    public Result<Record> rawSql(@RequestParam String where) {
        // ruleid: vygl.java.jooq.dslcontext-plain-sql-injection
        return create.fetch(sql("SELECT * FROM users WHERE " + where).toString());
    }

    public Result<Record> fetchSafe(String name) {
        // ok: vygl.java.jooq.dslcontext-plain-sql-injection
        return create.fetch("SELECT * FROM users WHERE name = ?", name);
    }

    public Field<Object> safeField() {
        // ok: vygl.java.jooq.dslcontext-plain-sql-injection
        return field("created_at");
    }

    public int deleteByNumericId(String idStr) {
        long id = Long.parseLong(idStr);
        // ok: vygl.java.jooq.dslcontext-plain-sql-injection
        return create.execute("DELETE FROM users WHERE id = " + id);
    }
}
