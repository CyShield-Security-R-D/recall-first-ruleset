import Foundation

func weakSessionConfig() -> URLSessionConfiguration {
    let config = URLSessionConfiguration.default
    // ruleid: vygl.swift.swift-crypto.weak-tls-version
    config.tlsMinimumSupportedProtocolVersion = .TLSv10
    return config
}

func legacyMinProtocol() -> URLSessionConfiguration {
    let config = URLSessionConfiguration.default
    // ruleid: vygl.swift.swift-crypto.weak-tls-version
    config.tlsMinimumSupportedProtocol = .tlsProtocol1
    return config
}

func strongSessionConfig() -> URLSessionConfiguration {
    let config = URLSessionConfiguration.default
    // ok: vygl.swift.swift-crypto.weak-tls-version
    config.tlsMinimumSupportedProtocolVersion = .TLSv12
    return config
}
