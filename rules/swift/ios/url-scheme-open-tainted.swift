import UIKit

class DeepLinkRouter {
    var inputField: UITextField!

    func openFromField() {
        let raw = inputField.text ?? ""
        let url = URL(string: raw)!
        // ruleid: vygl.swift.ios.url-scheme-open-tainted
        UIApplication.shared.open(url, options: [:], completionHandler: nil)
    }

    func openFromIncomingURL(_ incoming: URL) {
        let target = incoming.query ?? ""
        let url = URL(string: target)!
        // ruleid: vygl.swift.ios.url-scheme-open-tainted
        UIApplication.shared.openURL(url)
    }

    func openStaticSettings() {
        let url = URL(string: UIApplication.openSettingsURLString)!
        // ok: vygl.swift.ios.url-scheme-open-tainted
        UIApplication.shared.open(url, options: [:], completionHandler: nil)
    }

    func openValidated() {
        let raw = inputField.text ?? ""
        guard raw.hasPrefix("https://"), let url = URL(string: raw) else { return }
        // ok: vygl.swift.ios.url-scheme-open-tainted
        UIApplication.shared.open(url, options: [:], completionHandler: nil)
    }
}
