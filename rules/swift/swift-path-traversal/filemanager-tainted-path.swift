import Foundation

class FileStore {
    let fm = FileManager.default
    let base = "/var/app/data/"

    func readContents(req: URLRequest) {
        let name = req.value(forHTTPHeaderField: "X-File")!
        let path = base + name
        // ruleid: vygl.swift.swift-path-traversal.filemanager-tainted-path
        let data = fm.contents(atPath: path)
        print(data as Any)
    }

    func listDir(tf: UITextField) {
        let name = tf.text!
        // ruleid: vygl.swift.swift-path-traversal.filemanager-tainted-path
        let items = try? fm.contentsOfDirectory(atPath: name)
        print(items as Any)
    }

    func deleteFile() {
        let name = CommandLine.arguments[1]
        // ruleid: vygl.swift.swift-path-traversal.filemanager-tainted-path
        try? fm.removeItem(atPath: base + name)
    }

    func copyUploaded(tf: UITextField) {
        let dest = tf.text!
        // ruleid: vygl.swift.swift-path-traversal.filemanager-tainted-path
        try? fm.copyItem(atPath: "/tmp/upload", toPath: dest)
    }

    func moveByUrl(req: URLRequest) {
        let last = req.url!.lastPathComponent
        // ruleid: vygl.swift.swift-path-traversal.filemanager-tainted-path
        let url = URL(fileURLWithPath: base + last)
        // ruleid: vygl.swift.swift-path-traversal.filemanager-tainted-path
        try? fm.moveItem(at: URL(fileURLWithPath: "/tmp/x"), to: url)
    }

    func createFromInput() {
        let name = ProcessInfo.processInfo.environment["FNAME"]!
        // ruleid: vygl.swift.swift-path-traversal.filemanager-tainted-path
        fm.createFile(atPath: base + name, contents: Data())
    }

    func makeDir() {
        let name = UserDefaults.standard.string(forKey: "dir")!
        // ruleid: vygl.swift.swift-path-traversal.filemanager-tainted-path
        try? fm.createDirectory(atPath: name, withIntermediateDirectories: true)
    }

    func checkExists(tf: UITextField) {
        let name = tf.text!
        // ruleid: vygl.swift.swift-path-traversal.filemanager-tainted-path
        let ok = fm.fileExists(atPath: base + name)
        print(ok)
    }

    func attrs(req: URLRequest) {
        let name = req.value(forHTTPHeaderField: "X-File")!
        // ruleid: vygl.swift.swift-path-traversal.filemanager-tainted-path
        let a = try? fm.attributesOfItem(atPath: name)
        print(a as Any)
    }

    // ok: vygl.swift.swift-path-traversal.filemanager-tainted-path
    func safeRead() {
        let name = "config.json"
        let data = fm.contents(atPath: base + name)
        print(data as Any)
    }

    // Safe: `.filename` on a trusted config object is NOT user input. The deleted
    // naming-convention pseudo-source ($X.filename) used to false-positive here.
    func trustedConfig(_ cfg: StorageConfig) {
        let name = cfg.filename
        // ok: vygl.swift.swift-path-traversal.filemanager-tainted-path
        let data = fm.contents(atPath: base + name)
        print(data as Any)
    }
}
