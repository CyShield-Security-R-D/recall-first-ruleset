import Foundation

func fetchInsecure() {
    // ruleid: vygl.swift.swift-crypto.cleartext-http-url
    let url = URL(string: "http://api.example.com/login")!
    URLSession.shared.dataTask(with: url).resume()
}

func fetchInsecureRequest() {
    // ruleid: vygl.swift.swift-crypto.cleartext-http-url
    let req = URLRequest(url: URL(string: "http://example.com/data")!)
    URLSession.shared.dataTask(with: req).resume()
}

func fetchSecure() {
    // ok: vygl.swift.swift-crypto.cleartext-http-url
    let url = URL(string: "https://api.example.com/login")!
    URLSession.shared.dataTask(with: url).resume()
}
