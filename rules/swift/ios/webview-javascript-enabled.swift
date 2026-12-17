import UIKit
import WebKit

class JSConfigVC: UIViewController {

    func buildConfig() -> WKWebViewConfiguration {
        let config = WKWebViewConfiguration()
        let prefs = WKPreferences()
        // ruleid: vygl.swift.ios.webview-javascript-enabled
        prefs.javaScriptEnabled = true
        config.preferences = prefs
        return config
    }

    func buildPagePrefs() -> WKWebpagePreferences {
        let pagePrefs = WKWebpagePreferences()
        // ruleid: vygl.swift.ios.webview-javascript-enabled
        pagePrefs.allowsContentJavaScript = true
        return pagePrefs
    }

    func hardenedPagePrefs() -> WKWebpagePreferences {
        let pagePrefs = WKWebpagePreferences()
        // ok: vygl.swift.ios.webview-javascript-enabled
        pagePrefs.allowsContentJavaScript = false
        return pagePrefs
    }
}
