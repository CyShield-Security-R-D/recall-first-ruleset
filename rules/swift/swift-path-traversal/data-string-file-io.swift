import Foundation

class FileIO {
    let base = "/var/app/data/"

    func readString(req: URLRequest) {
        let name = req.value(forHTTPHeaderField: "X-File")!
        // ruleid: vygl.swift.swift-path-traversal.data-string-file-io
        let s = try? String(contentsOfFile: base + name, encoding: .utf8)
        print(s as Any)
    }

    func readStringUrl(tf: UITextField) {
        let p = tf.text!
        let url = URL(fileURLWithPath: p)
        // ruleid: vygl.swift.swift-path-traversal.data-string-file-io
        let s = try? String(contentsOf: url, encoding: .utf8)
        print(s as Any)
    }

    func readData() {
        let name = CommandLine.arguments[1]
        let url = URL(fileURLWithPath: base + name)
        // ruleid: vygl.swift.swift-path-traversal.data-string-file-io
        let d = try? Data(contentsOf: url)
        print(d as Any)
    }

    func readNSData(req: URLRequest) {
        let name = req.value(forHTTPHeaderField: "X-File")!
        // ruleid: vygl.swift.swift-path-traversal.data-string-file-io
        let d = NSData(contentsOfFile: base + name)
        print(d as Any)
    }

    func readPlist(tf: UITextField) {
        let name = tf.text!
        // ruleid: vygl.swift.swift-path-traversal.data-string-file-io
        let dict = NSDictionary(contentsOfFile: base + name)
        print(dict as Any)
    }

    func writeData(req: URLRequest, payload: Data) {
        let name = req.value(forHTTPHeaderField: "X-File")!
        let url = URL(fileURLWithPath: base + name)
        // ruleid: vygl.swift.swift-path-traversal.data-string-file-io
        try? payload.write(to: url)
    }

    func writeString(tf: UITextField, body: String) {
        let name = tf.text!
        // ruleid: vygl.swift.swift-path-traversal.data-string-file-io
        try? body.write(toFile: base + name, atomically: true, encoding: .utf8)
    }

    // ok: vygl.swift.swift-path-traversal.data-string-file-io
    func readFixed() {
        let s = try? String(contentsOfFile: base + "settings.json", encoding: .utf8)
        print(s as Any)
    }

    // Safe: `.filename` on a trusted config object is NOT user input. The deleted
    // naming-convention pseudo-source ($X.filename) used to false-positive here.
    func trustedConfig(_ cfg: StorageConfig) {
        let name = cfg.filename
        // ok: vygl.swift.swift-path-traversal.data-string-file-io
        let s = try? String(contentsOfFile: base + name, encoding: .utf8)
        print(s as Any)
    }
}
