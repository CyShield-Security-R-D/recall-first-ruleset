import Foundation

class PathBuilder {
    let baseURL = URL(fileURLWithPath: "/var/app/data")

    func buildUrl(req: URLRequest) {
        let name = req.value(forHTTPHeaderField: "X-File")!
        // ruleid: vygl.swift.swift-path-traversal.path-component-from-untrusted
        let u = baseURL.appendingPathComponent(name)
        print(u)
    }

    func buildUrlExt(tf: UITextField) {
        let ext = tf.text!
        // ruleid: vygl.swift.swift-path-traversal.path-component-from-untrusted
        let u = baseURL.appendingPathExtension(ext)
        print(u)
    }

    func buildNSString() {
        let name = CommandLine.arguments[1]
        let base: NSString = "/var/app/data"
        // ruleid: vygl.swift.swift-path-traversal.path-component-from-untrusted
        let p = base.stringByAppendingPathComponent(name)
        print(p)
    }

    // ok: vygl.swift.swift-path-traversal.path-component-from-untrusted
    func buildFixed() {
        let u = baseURL.appendingPathComponent("report.pdf")
        print(u)
    }

    // Safe: `.filename` on a trusted config object is NOT user input. The deleted
    // naming-convention pseudo-source ($X.filename) used to false-positive here.
    func trustedConfig(_ cfg: StorageConfig) {
        let name = cfg.filename
        // ok: vygl.swift.swift-path-traversal.path-component-from-untrusted
        let u = baseURL.appendingPathComponent(name)
        print(u)
    }
}
