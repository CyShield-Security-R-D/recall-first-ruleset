import SQLite
import Foundation

final class SQLiteSwiftStore {
    let db: Connection

    init(_ c: Connection) { self.db = c }

    func runInterp(_ tf: UITextField) throws {
        let name = tf.text ?? ""
        // ruleid: vygl.swift.swift-sqli.sqlite-swift-raw-sql-taint
        try db.run("UPDATE users SET name = '\(name)'")
    }

    func executeConcat(_ req: URLRequest) throws {
        let id = req.value(forHTTPHeaderField: "X-Id") ?? ""
        // ruleid: vygl.swift.swift-sqli.sqlite-swift-raw-sql-taint
        try db.execute("DELETE FROM users WHERE id = " + id)
    }

    func prepareConcat(_ url: URL) throws {
        let q = url.query ?? ""
        // ruleid: vygl.swift.swift-sqli.sqlite-swift-raw-sql-taint
        let stmt = try db.prepare("SELECT * FROM t WHERE c = '" + q + "'")
        _ = stmt
    }

    func scalarConcat(_ ud: UserDefaults) throws {
        let v = ud.string(forKey: "v") ?? ""
        // ruleid: vygl.swift.swift-sqli.sqlite-swift-raw-sql-taint
        let n = try db.scalar("SELECT count(*) FROM t WHERE c = '" + v + "'")
        _ = n
    }

    func rowIteratorConcat(_ comp: URLComponents) throws {
        let v = comp.queryItems?.first(where: { $0.name == "q" })?.value ?? ""
        // ruleid: vygl.swift.swift-sqli.sqlite-swift-raw-sql-taint
        let it = try db.prepareRowIterator("SELECT * FROM t WHERE c = '\(v)'")
        _ = it
    }

    // Safe: value passed as a bound parameter, not interpolated.
    func safeBinding(_ tf: UITextField) throws {
        let name = tf.text ?? ""
        // ok: vygl.swift.swift-sqli.sqlite-swift-raw-sql-taint
        try db.run("UPDATE users SET name = ?", name)
    }

    // Safe: `.username` on a trusted DB-model row is NOT user input. The deleted
    // naming-convention pseudo-source ($X.username) used to false-positive here.
    func trustedRow(_ row: UserRow) throws {
        let name = row.username
        // ok: vygl.swift.swift-sqli.sqlite-swift-raw-sql-taint
        try db.run("UPDATE audit SET actor = '" + name + "'")
    }

    // Safe: value narrowed to an Int before it reaches the query.
    func sanitizedInt(_ tf: UITextField) throws {
        let id = Int(tf.text ?? "") ?? 0
        // ok: vygl.swift.swift-sqli.sqlite-swift-raw-sql-taint
        try db.run("DELETE FROM t WHERE id = \(id)")
    }
}
