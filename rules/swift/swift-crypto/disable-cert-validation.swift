import Foundation
import Alamofire

func acceptAnyCert(trust: SecTrust) {
    // ruleid: vygl.swift.swift-crypto.disable-cert-validation
    _ = SecTrustSetExceptions(trust, SecTrustCopyExceptions(trust))
}

func makeInsecureSession() -> Session {
    let manager = ServerTrustManager(evaluators: [
        // ruleid: vygl.swift.swift-crypto.disable-cert-validation
        "api.example.com": DisabledTrustEvaluator()
    ])
    return Session(serverTrustManager: manager)
}

func makeSecureSession() -> Session {
    let manager = ServerTrustManager(evaluators: [
        // ok: vygl.swift.swift-crypto.disable-cert-validation
        "api.example.com": PinnedCertificatesTrustEvaluator()
    ])
    return Session(serverTrustManager: manager)
}

func validateProperly(trust: SecTrust) -> Bool {
    var error: CFError?
    // ok: vygl.swift.swift-crypto.disable-cert-validation
    return SecTrustEvaluateWithError(trust, &error)
}
