import GRDB
import Foundation

final class GRDBStore {
    let dbQueue: DatabaseQueue

    init(_ q: DatabaseQueue) { self.dbQueue = q }

    func executeConcat(_ req: URLRequest) throws {
        let name = req.value(forHTTPHeaderField: "X-Name") ?? ""
        try dbQueue.write { db in
            // ruleid: vygl.swift.swift-sqli.grdb-raw-sql-taint
            try db.execute(sql: "UPDATE player SET name = '" + name + "'")
        }
    }

    func fetchRowConcat(_ tf: UITextField) throws {
        let term = tf.text ?? ""
        try dbQueue.read { db in
            // ruleid: vygl.swift.swift-sqli.grdb-raw-sql-taint
            _ = try Row.fetchAll(db, sql: "SELECT * FROM t WHERE c = '\(term)'")
        }
    }

    func fetchTypedConcat(_ url: URL) throws {
        let q = url.query ?? ""
        try dbQueue.read { db in
            // ruleid: vygl.swift.swift-sqli.grdb-raw-sql-taint
            _ = try String.fetchOne(db, sql: "SELECT name FROM t WHERE id = " + q)
        }
    }

    func makeStmtConcat() throws {
        let uid = UserDefaults.standard.string(forKey: "uid") ?? ""
        try dbQueue.write { db in
            // ruleid: vygl.swift.swift-sqli.grdb-raw-sql-taint
            let stmt = try db.makeStatement(sql: "DELETE FROM t WHERE id = " + uid)
            try stmt.execute()
        }
    }

    func cachedStmtConcat(_ comp: URLComponents) throws {
        let v = comp.queryItems?.first(where: { $0.name == "q" })?.value ?? ""
        try dbQueue.write { db in
            // ruleid: vygl.swift.swift-sqli.grdb-raw-sql-taint
            _ = try db.cachedStatement(sql: "SELECT * FROM t WHERE k = '\(v)'")
        }
    }

    func sqlRequestConcat(_ tf: UITextField) throws {
        let term = tf.text ?? ""
        try dbQueue.read { db in
            // ruleid: vygl.swift.swift-sqli.grdb-raw-sql-taint
            let r = SQLRequest<Row>(sql: "SELECT * FROM t WHERE n = '" + term + "'")
            _ = try r.fetchAll(db)
        }
    }

    // Safe: value bound via arguments placeholder, not concatenated.
    func safeArguments(_ tf: UITextField) throws {
        let name = tf.text ?? ""
        try dbQueue.write { db in
            // ok: vygl.swift.swift-sqli.grdb-raw-sql-taint
            try db.execute(sql: "UPDATE player SET name = ?", arguments: [name])
        }
    }

    // Safe: `.username` on a trusted DB-model row is NOT user input. The deleted
    // naming-convention pseudo-source ($X.username) used to false-positive here.
    func trustedRow(_ row: UserRow) throws {
        let name = row.username
        try dbQueue.write { db in
            // ok: vygl.swift.swift-sqli.grdb-raw-sql-taint
            try db.execute(sql: "UPDATE audit SET actor = '" + name + "'")
        }
    }

    // Safe: value narrowed to an Int before it reaches the query.
    func sanitizedInt(_ tf: UITextField) throws {
        let id = Int(tf.text ?? "") ?? 0
        try dbQueue.read { db in
            // ok: vygl.swift.swift-sqli.grdb-raw-sql-taint
            _ = try Row.fetchAll(db, sql: "SELECT * FROM t WHERE id = \(id)")
        }
    }
}
