import java.sql.Connection
import javax.servlet.http.HttpServletRequest

fun lookupUser(conn: Connection, req: HttpServletRequest) {
    val name = req.getParameter("name")
    val stmt = conn.createStatement()
    // ruleid: vygl.kotlin.kotlin-stdlib.jdbc-sql-injection
    stmt.executeQuery("SELECT * FROM users WHERE name = '$name'")
}

// Same accessor name on a receiver that is not a servlet request: not request data.
fun lookupUserOtherReceiverType(conn: Connection, req: LocalSettings) {
    val name = req.getParameter("name")
    val stmt = conn.createStatement()
    // ok: vygl.kotlin.kotlin-stdlib.jdbc-sql-injection
    stmt.executeQuery("SELECT * FROM users WHERE name = '$name'")
}

fun deleteLog(conn: Connection, req: HttpServletRequest) {
    val q = req.getHeader("X-Filter")
    val stmt = conn.createStatement()
    // ruleid: vygl.kotlin.kotlin-stdlib.jdbc-sql-injection
    stmt.executeUpdate("DELETE FROM logs WHERE msg = '" + q + "'")
}

fun buildPrepared(conn: Connection, req: HttpServletRequest) {
    val col = req.getParameter("col")
    // ruleid: vygl.kotlin.kotlin-stdlib.jdbc-sql-injection
    conn.prepareStatement("SELECT $col FROM users")
}

fun bigUpdate(conn: Connection, req: HttpServletRequest) {
    val v = req.getQueryString()
    val stmt = conn.createStatement()
    // ruleid: vygl.kotlin.kotlin-stdlib.jdbc-sql-injection
    stmt.executeLargeUpdate("UPDATE t SET a = '$v'")
}

fun batched(conn: Connection, req: HttpServletRequest) {
    val v = req.getHeader("X-Q")
    val stmt = conn.createStatement()
    // ruleid: vygl.kotlin.kotlin-stdlib.jdbc-sql-injection
    stmt.addBatch("INSERT INTO t(a) VALUES('$v')")
}

fun callable(conn: Connection, req: HttpServletRequest) {
    val proc = req.getParameter("p")
    // ruleid: vygl.kotlin.kotlin-stdlib.jdbc-sql-injection
    conn.prepareCall("{call $proc()}")
}

fun chained(conn: Connection, req: HttpServletRequest) {
    val name = req.getParameter("name")
    // ruleid: vygl.kotlin.kotlin-stdlib.jdbc-sql-injection
    conn.createStatement().executeQuery("SELECT * FROM u WHERE n = '$name'")
}

fun safeParam(conn: Connection, req: HttpServletRequest) {
    val name = req.getParameter("name")
    // ok: vygl.kotlin.kotlin-stdlib.jdbc-sql-injection
    val ps = conn.prepareStatement("SELECT * FROM users WHERE name = ?")
    ps.setString(1, name)
    ps.executeQuery()
}

fun safeId(conn: Connection, req: HttpServletRequest) {
    val id = req.getParameter("id").toInt()
    val stmt = conn.createStatement()
    // ok: vygl.kotlin.kotlin-stdlib.jdbc-sql-injection
    stmt.executeQuery("SELECT * FROM users WHERE id = $id")
}
