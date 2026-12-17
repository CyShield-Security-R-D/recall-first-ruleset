import javax.servlet.http.HttpServletRequest

// Kotlin Exposed
fun exposedExec(req: HttpServletRequest) {
    val name = req.getParameter("name")
    transaction {
        // ruleid: vygl.kotlin.kotlin-stdlib.orm-raw-sql-injection
        exec("SELECT * FROM users WHERE name = '$name'")
    }
}

// Same accessor name on a receiver that is not a servlet request: not request data.
fun exposedExecOtherReceiverType(req: LocalSettings) {
    val name = req.getParameter("name")
    transaction {
        // ok: vygl.kotlin.kotlin-stdlib.orm-raw-sql-injection
        exec("SELECT * FROM users WHERE name = '$name'")
    }
}

fun exposedTxExec(req: HttpServletRequest, tx: Transaction) {
    val id = req.getQueryString()
    // ruleid: vygl.kotlin.kotlin-stdlib.orm-raw-sql-injection
    tx.exec("DELETE FROM users WHERE id = $id")
}

fun exposedMap(req: HttpServletRequest) {
    val v = req.getHeader("X-Q")
    // ruleid: vygl.kotlin.kotlin-stdlib.orm-raw-sql-injection
    "SELECT * FROM t WHERE c = '$v'".execAndMap { it.getString(1) }
}

// Spring JdbcTemplate
fun springQuery(req: HttpServletRequest, jt: org.springframework.jdbc.core.JdbcTemplate) {
    val name = req.getParameter("name")
    // ruleid: vygl.kotlin.kotlin-stdlib.orm-raw-sql-injection
    jt.queryForObject("SELECT id FROM u WHERE n = '$name'", Long::class.java)
}

fun springUpdate(req: HttpServletRequest, jt: org.springframework.jdbc.core.JdbcTemplate) {
    val v = req.getParameter("v")
    // ruleid: vygl.kotlin.kotlin-stdlib.orm-raw-sql-injection
    jt.update("UPDATE t SET a = '$v'")
}

fun springQueryForList(req: HttpServletRequest, jt: org.springframework.jdbc.core.JdbcTemplate) {
    val v = req.getParameter("v")
    // ruleid: vygl.kotlin.kotlin-stdlib.orm-raw-sql-injection
    jt.queryForList("SELECT * FROM t WHERE a = '$v'")
}

// jOOQ plain SQL
fun jooqFetch(req: HttpServletRequest, dsl: org.jooq.DSLContext) {
    val c = req.getParameter("c")
    // ruleid: vygl.kotlin.kotlin-stdlib.orm-raw-sql-injection
    dsl.fetch("SELECT * FROM t WHERE x = '$c'")
}

fun jooqField(req: HttpServletRequest) {
    val c = req.getParameter("c")
    // ruleid: vygl.kotlin.kotlin-stdlib.orm-raw-sql-injection
    DSL.condition("status = '$c'")
}

// Hibernate / JPA
fun jpaNative(req: HttpServletRequest, em: javax.persistence.EntityManager) {
    val name = req.getParameter("name")
    // ruleid: vygl.kotlin.kotlin-stdlib.orm-raw-sql-injection
    em.createNativeQuery("SELECT * FROM users WHERE name = '$name'")
}

fun hibernateSql(req: HttpServletRequest, session: org.hibernate.Session) {
    val name = req.getParameter("name")
    // ruleid: vygl.kotlin.kotlin-stdlib.orm-raw-sql-injection
    session.createSQLQuery("SELECT * FROM users WHERE name = '$name'")
}

// Android Room raw query
fun roomRaw(intent: android.content.Intent) {
    val name = intent.getStringExtra("name")
    // ruleid: vygl.kotlin.kotlin-stdlib.orm-raw-sql-injection
    SimpleSQLiteQuery("SELECT * FROM users WHERE name = '$name'")
}

// Safe: constant SQL, no untrusted data reaches the sink
fun springSafe(jt: org.springframework.jdbc.core.JdbcTemplate) {
    // ok: vygl.kotlin.kotlin-stdlib.orm-raw-sql-injection
    jt.queryForObject("SELECT id FROM u WHERE n = ?", Long::class.java)
}

// Safe: numeric coercion
fun exposedSafeId(req: HttpServletRequest, tx: Transaction) {
    val id = req.getParameter("id").toInt()
    // ok: vygl.kotlin.kotlin-stdlib.orm-raw-sql-injection
    tx.exec("SELECT * FROM users WHERE id = $id")
}
