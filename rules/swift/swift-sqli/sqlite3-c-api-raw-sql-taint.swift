import SQLite3
import Foundation

final class SQLite3CStore {
    var dbHandle: OpaquePointer?

    func execConcat(_ tf: UITextField) {
        let name = tf.text ?? ""
        let sql = "UPDATE users SET name = '" + name + "'"
        // ruleid: vygl.swift.swift-sqli.sqlite3-c-api-raw-sql-taint
        sqlite3_exec(dbHandle, sql, nil, nil, nil)
    }

    func prepareV2Interp(_ req: URLRequest) {
        let id = req.value(forHTTPHeaderField: "X-Id") ?? ""
        var stmt: OpaquePointer?
        let sql = "SELECT * FROM users WHERE id = \(id)"
        // ruleid: vygl.swift.swift-sqli.sqlite3-c-api-raw-sql-taint
        sqlite3_prepare_v2(dbHandle, sql, -1, &stmt, nil)
    }

    func prepareV3Concat(_ url: URL) {
        let q = url.query ?? ""
        var stmt: OpaquePointer?
        // ruleid: vygl.swift.swift-sqli.sqlite3-c-api-raw-sql-taint
        sqlite3_prepare_v3(dbHandle, "SELECT * FROM t WHERE c = '" + q + "'", -1, 0, &stmt, nil)
    }

    func mprintfFormat(_ ud: UserDefaults) {
        let v = ud.string(forKey: "v") ?? ""
        // ruleid: vygl.swift.swift-sqli.sqlite3-c-api-raw-sql-taint
        let sql = sqlite3_mprintf("SELECT * FROM t WHERE c = '%s'", v)
        // ruleid: vygl.swift.swift-sqli.sqlite3-c-api-raw-sql-taint
        sqlite3_exec(dbHandle, sql, nil, nil, nil)
    }

    func prepareInterp(_ comp: URLComponents) {
        let v = comp.queryItems?.first(where: { $0.name == "q" })?.value ?? ""
        var stmt: OpaquePointer?
        // ruleid: vygl.swift.swift-sqli.sqlite3-c-api-raw-sql-taint
        sqlite3_prepare(dbHandle, "SELECT * FROM t WHERE c = '\(v)'", -1, &stmt, nil)
    }

    // Safe: literal SQL with a placeholder; the user value is bound separately.
    func safeBind(_ tf: UITextField) {
        let name = tf.text ?? ""
        var stmt: OpaquePointer?
        // ok: vygl.swift.swift-sqli.sqlite3-c-api-raw-sql-taint
        sqlite3_prepare_v2(dbHandle, "UPDATE users SET name = ?", -1, &stmt, nil)
        sqlite3_bind_text(stmt, 1, name, -1, nil)
    }

    // Safe: `.username` on a trusted DB-model row is NOT user input. The deleted
    // naming-convention pseudo-source ($X.username) used to false-positive here.
    func trustedRow(_ row: UserRow) {
        let name = row.username
        let sql = "UPDATE audit SET actor = '" + name + "'"
        // ok: vygl.swift.swift-sqli.sqlite3-c-api-raw-sql-taint
        sqlite3_exec(dbHandle, sql, nil, nil, nil)
    }

    // Safe: value narrowed to an Int before it reaches the query.
    func sanitizedInt(_ tf: UITextField) {
        let id = Int(tf.text ?? "") ?? 0
        let sql = "SELECT * FROM users WHERE id = \(id)"
        // ok: vygl.swift.swift-sqli.sqlite3-c-api-raw-sql-taint
        sqlite3_exec(dbHandle, sql, nil, nil, nil)
    }
}
