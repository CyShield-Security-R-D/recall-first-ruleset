import Foundation

class BundleLoader {

    func loadPath(req: URLRequest) {
        let name = req.value(forHTTPHeaderField: "X-Res")!
        // ruleid: vygl.swift.swift-path-traversal.bundle-resource-tainted-name
        let p = Bundle.main.path(forResource: name, ofType: "json")
        print(p as Any)
    }

    func loadUrl(tf: UITextField) {
        let name = tf.text!
        // ruleid: vygl.swift.swift-path-traversal.bundle-resource-tainted-name
        let u = Bundle.main.url(forResource: name, withExtension: "plist")
        print(u as Any)
    }

    func loadUrls() {
        let ext = CommandLine.arguments[1]
        // ruleid: vygl.swift.swift-path-traversal.bundle-resource-tainted-name
        let us = Bundle.main.urls(forResourcesWithExtension: ext, subdirectory: nil)
        print(us as Any)
    }

    // ok: vygl.swift.swift-path-traversal.bundle-resource-tainted-name
    func loadFixed() {
        let p = Bundle.main.path(forResource: "config", ofType: "json")
        print(p as Any)
    }

    // Safe: `.filename` on a trusted config object is NOT user input. The deleted
    // naming-convention pseudo-source ($X.filename) used to false-positive here.
    func trustedConfig(_ cfg: StorageConfig) {
        let name = cfg.filename
        // ok: vygl.swift.swift-path-traversal.bundle-resource-tainted-name
        let p = Bundle.main.path(forResource: name, ofType: "json")
        print(p as Any)
    }
}
