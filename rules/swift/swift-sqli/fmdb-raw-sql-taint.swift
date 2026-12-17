import FMDB
import Foundation

final class FMDBStore {
    let db: FMDatabase

    init(_ d: FMDatabase) { self.db = d }

    func queryConcat(_ tf: UITextField) {
        let name = tf.text ?? ""
        // ruleid: vygl.swift.swift-sqli.fmdb-raw-sql-taint
        let rs = db.executeQuery("SELECT * FROM users WHERE name = '" + name + "'")
        _ = rs
    }

    func updateInterp(_ req: URLRequest) {
        let id = req.value(forHTTPHeaderField: "X-Id") ?? ""
        // ruleid: vygl.swift.swift-sqli.fmdb-raw-sql-taint
        db.executeUpdate("DELETE FROM users WHERE id = \(id)")
    }

    func statementsConcat(_ url: URL) {
        let q = url.query ?? ""
        // ruleid: vygl.swift.swift-sqli.fmdb-raw-sql-taint
        db.executeStatements("UPDATE t SET v = '" + q + "'")
    }

    func queryFormat(_ ud: UserDefaults) {
        let v = ud.string(forKey: "v") ?? ""
        // ruleid: vygl.swift.swift-sqli.fmdb-raw-sql-taint
        let rs = db.executeQueryWithFormat("SELECT * FROM t WHERE c = '%@'", v)
        _ = rs
    }

    func updateFormat(_ comp: URLComponents) {
        let v = comp.queryItems?.first(where: { $0.name == "q" })?.value ?? ""
        // ruleid: vygl.swift.swift-sqli.fmdb-raw-sql-taint
        db.executeUpdateWithFormat("UPDATE t SET c = '%@'", v)
    }

    // Safe: parameter bound via `values:` placeholder, not concatenated.
    func safeValues(_ tf: UITextField) throws {
        let name = tf.text ?? ""
        // ok: vygl.swift.swift-sqli.fmdb-raw-sql-taint
        let rs = try db.executeQuery("SELECT * FROM users WHERE name = ?", values: [name])
        _ = rs
    }

    // Safe: `.username` on a trusted DB-model row is NOT user input. The deleted
    // naming-convention pseudo-source ($X.username) used to false-positive here.
    func trustedRow(_ row: UserRow) {
        let name = row.username
        // ok: vygl.swift.swift-sqli.fmdb-raw-sql-taint
        let rs = db.executeQuery("SELECT * FROM audit WHERE actor = '" + name + "'")
        _ = rs
    }

    // Safe: value narrowed to an Int before it reaches the query.
    func sanitizedInt(_ tf: UITextField) {
        let raw = tf.text ?? ""
        let id = Int(raw) ?? 0
        // ok: vygl.swift.swift-sqli.fmdb-raw-sql-taint
        let rs = db.executeQuery("SELECT * FROM users WHERE id = \(id)")
        _ = rs
    }
}
