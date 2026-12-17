import Foundation

class Handles {
    let base = "/var/app/data/"

    func openRead(req: URLRequest) {
        let name = req.value(forHTTPHeaderField: "X-File")!
        // ruleid: vygl.swift.swift-path-traversal.filehandle-stream-tainted-path
        let fh = FileHandle(forReadingAtPath: base + name)
        print(fh as Any)
    }

    func openWrite(tf: UITextField) {
        let name = tf.text!
        // ruleid: vygl.swift.swift-path-traversal.filehandle-stream-tainted-path
        let fh = FileHandle(forWritingAtPath: base + name)
        print(fh as Any)
    }

    func openUpdate() {
        let name = CommandLine.arguments[1]
        // ruleid: vygl.swift.swift-path-traversal.filehandle-stream-tainted-path
        let fh = FileHandle(forUpdatingAtPath: name)
        print(fh as Any)
    }

    func inStream(req: URLRequest) {
        let name = req.value(forHTTPHeaderField: "X-File")!
        // ruleid: vygl.swift.swift-path-traversal.filehandle-stream-tainted-path
        let s = InputStream(fileAtPath: base + name)
        print(s as Any)
    }

    func inStreamUrl(tf: UITextField) {
        let name = tf.text!
        let url = URL(fileURLWithPath: base + name)
        // ruleid: vygl.swift.swift-path-traversal.filehandle-stream-tainted-path
        let s = InputStream(url: url)
        print(s as Any)
    }

    func outStream(tf: UITextField) {
        let name = tf.text!
        // ruleid: vygl.swift.swift-path-traversal.filehandle-stream-tainted-path
        let s = OutputStream(toFileAtPath: base + name, append: true)
        print(s as Any)
    }

    // ok: vygl.swift.swift-path-traversal.filehandle-stream-tainted-path
    func openFixed() {
        let fh = FileHandle(forReadingAtPath: base + "log.txt")
        print(fh as Any)
    }

    // Safe: `.filename` on a trusted config object is NOT user input. The deleted
    // naming-convention pseudo-source ($X.filename) used to false-positive here.
    func trustedConfig(_ cfg: StorageConfig) {
        let name = cfg.filename
        // ok: vygl.swift.swift-path-traversal.filehandle-stream-tainted-path
        let fh = FileHandle(forReadingAtPath: base + name)
        print(fh as Any)
    }
}
