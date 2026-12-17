import Foundation

class PosixIO {
    let base = "/var/app/data/"

    func openFile(req: URLRequest) {
        let name = req.value(forHTTPHeaderField: "X-File")!
        // ruleid: vygl.swift.swift-path-traversal.posix-open-tainted-path
        let fp = fopen(base + name, "r")
        print(fp as Any)
    }

    func openFd(tf: UITextField) {
        let name = tf.text!
        // ruleid: vygl.swift.swift-path-traversal.posix-open-tainted-path
        let fd = Darwin.open(base + name, O_RDONLY)
        print(fd)
    }

    func removeFile() {
        let name = CommandLine.arguments[1]
        // ruleid: vygl.swift.swift-path-traversal.posix-open-tainted-path
        _ = unlink(base + name)
    }

    func renameFile(tf: UITextField) {
        let name = tf.text!
        // ruleid: vygl.swift.swift-path-traversal.posix-open-tainted-path
        _ = rename("/tmp/x", base + name)
    }

    func statFile(req: URLRequest) {
        let name = req.value(forHTTPHeaderField: "X-File")!
        var st = stat()
        // ruleid: vygl.swift.swift-path-traversal.posix-open-tainted-path
        _ = stat(base + name, &st)
    }

    func resolve(tf: UITextField) {
        let name = tf.text!
        // ruleid: vygl.swift.swift-path-traversal.posix-open-tainted-path
        let r = realpath(base + name, nil)
        print(r as Any)
    }

    // ok: vygl.swift.swift-path-traversal.posix-open-tainted-path
    func openFixed() {
        let fp = fopen(base + "data.bin", "r")
        print(fp as Any)
    }

    // Safe: `.path` on a trusted config object is NOT user input. The deleted
    // naming-convention pseudo-source ($X.path) used to false-positive here.
    func trustedConfig(_ cfg: StorageConfig) {
        let name = cfg.path
        // ok: vygl.swift.swift-path-traversal.posix-open-tainted-path
        let fp = fopen(base + name, "r")
        print(fp as Any)
    }
}
