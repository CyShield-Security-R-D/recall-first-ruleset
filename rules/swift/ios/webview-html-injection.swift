import UIKit
import WebKit

class HtmlInjectionVC: UIViewController {
    var webView: WKWebView!
    var legacyWebView: UIWebView!
    var searchField: UITextField!
    var noteView: UITextView!

    func renderSearch() {
        let term = searchField.text
        let html = "<h1>Results for \(term ?? "")</h1>"
        // ruleid: vygl.swift.ios.webview-html-injection
        webView.loadHTMLString(html, baseURL: nil)
    }

    func runNote() {
        let note = noteView.text
        // ruleid: vygl.swift.ios.webview-html-injection
        webView.evaluateJavaScript("showNote('\(note ?? "")')")
    }

    func legacyEval() {
        let term = searchField.text
        // ruleid: vygl.swift.ios.webview-html-injection
        legacyWebView.stringByEvaluatingJavaScript(from: "find('\(term ?? "")')")
    }

    func loadStaticTemplate() {
        let html = "<h1>Welcome</h1>"
        // ok: vygl.swift.ios.webview-html-injection
        webView.loadHTMLString(html, baseURL: nil)
    }

    func escapedSearch() {
        let term = searchField.text?.addingPercentEncoding(withAllowedCharacters: .alphanumerics)
        let html = "<h1>\(term ?? "")</h1>"
        // ok: vygl.swift.ios.webview-html-injection
        webView.loadHTMLString(html, baseURL: nil)
    }
}
