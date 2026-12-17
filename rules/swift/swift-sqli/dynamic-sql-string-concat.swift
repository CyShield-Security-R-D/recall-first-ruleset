import GRDB
import FMDB
import SQLite
import SQLite3
import Foundation

final class DynamicSQLStore {
    let dbQueue: DatabaseQueue
    let fmdb: FMDatabase
    let conn: Connection
    var dbHandle: OpaquePointer?

    init(_ q: DatabaseQueue, _ f: FMDatabase, _ c: Connection) {
        self.dbQueue = q; self.fmdb = f; self.conn = c
    }

    // GRDB: interpolated sql string (source not in any taint list).
    func grdbInterp(_ col: String) throws {
        try dbQueue.write { db in
            // ruleid: vygl.swift.swift-sqli.dynamic-sql-string-concat
            try db.execute(sql: "DELETE FROM t WHERE \(col) = 1")
        }
    }

    // FMDB: concatenated sql string.
    func fmdbConcat(_ order: String) {
        // ruleid: vygl.swift.swift-sqli.dynamic-sql-string-concat
        let rs = fmdb.executeQuery("SELECT * FROM t ORDER BY " + order)
        _ = rs
    }

    // SQLite.swift: interpolated sql string.
    func sqliteSwiftInterp(_ table: String) throws {
        // ruleid: vygl.swift.swift-sqli.dynamic-sql-string-concat
        try conn.run("DROP TABLE \(table)")
    }

    // raw sqlite3: concatenated sql string.
    func sqlite3Concat(_ clause: String) {
        // ruleid: vygl.swift.swift-sqli.dynamic-sql-string-concat
        sqlite3_exec(dbHandle, "SELECT * FROM t WHERE " + clause, nil, nil, nil)
    }

    // Safe: static literal SQL, no concatenation or interpolation.
    func staticLiteral() throws {
        try dbQueue.write { db in
            // ok: vygl.swift.swift-sqli.dynamic-sql-string-concat
            try db.execute(sql: "DELETE FROM t WHERE id = 1")
        }
    }
}
