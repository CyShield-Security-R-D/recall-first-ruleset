import io.ktor.server.application.*
import io.ktor.server.request.*
import io.ktor.server.response.*
import io.ktor.server.routing.*
import java.sql.Connection
import java.sql.Statement

fun Route.userRoutes(connection: Connection) {
    get("/user") {
        val name = call.parameters["name"]
        val stmt: Statement = connection.createStatement()
        // ruleid: vygl.kotlin.ktor.sql-injection
        stmt.executeQuery("SELECT * FROM users WHERE name = '$name'")
    }

    get("/search") {
        val q = call.request.queryParameters["q"]
        val stmt = connection.createStatement()
        // ruleid: vygl.kotlin.ktor.sql-injection
        stmt.execute("DELETE FROM logs WHERE msg = '" + q + "'")
    }

    post("/order") {
        val body = call.receiveText()
        // ruleid: vygl.kotlin.ktor.sql-injection
        connection.prepareStatement("INSERT INTO o(d) VALUES('$body')")
    }

    get("/exposed") {
        val q = call.request.queryParameters["q"]
        transaction {
            // ruleid: vygl.kotlin.ktor.sql-injection
            exec("SELECT * FROM users WHERE name = '$q'")
        }
    }

    get("/exposed-tx") {
        val q = call.parameters["q"]
        // ruleid: vygl.kotlin.ktor.sql-injection
        tx.exec("DELETE FROM t WHERE c = '$q'")
    }

    get("/jdbc-template") {
        val name = call.parameters["name"]
        // ruleid: vygl.kotlin.ktor.sql-injection
        jdbcTemplate.queryForObject("SELECT id FROM u WHERE n = '$name'", Long::class.java)
    }

    get("/jdbc-update") {
        val v = call.request.queryParameters["v"]
        // ruleid: vygl.kotlin.ktor.sql-injection
        jdbcTemplate.update("UPDATE t SET a = '$v'")
    }

    get("/jooq") {
        val cond = call.parameters["c"]
        // ruleid: vygl.kotlin.ktor.sql-injection
        dsl.fetch("SELECT * FROM t WHERE x = '$cond'")
    }

    get("/by-id") {
        val id = call.parameters["id"]!!.toInt()
        val ps = connection.prepareStatement("SELECT * FROM users WHERE id = ?")
        // ok: vygl.kotlin.ktor.sql-injection
        ps.setInt(1, id)
        ps.executeQuery()
    }

    get("/safe") {
        val name = call.parameters["name"]
        // ok: vygl.kotlin.ktor.sql-injection
        val ps = connection.prepareStatement("SELECT * FROM users WHERE name = ?")
        ps.setString(1, name)
        ps.executeQuery()
    }
}
