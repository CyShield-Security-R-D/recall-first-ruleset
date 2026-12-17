import Foundation
import Security

func encryptRSAPKCS1(pubKey: SecKey, plaintext: Data) -> Data? {
    // ruleid: vygl.swift.swift-crypto.weak-rsa-padding
    let algorithm: SecKeyAlgorithm = .rsaEncryptionPKCS1
    var error: Unmanaged<CFError>?
    return SecKeyCreateEncryptedData(pubKey, algorithm, plaintext as CFData, &error) as Data?
}

func encryptRSARaw(pubKey: SecKey, plaintext: Data) -> Data? {
    // ruleid: vygl.swift.swift-crypto.weak-rsa-padding
    let algorithm: SecKeyAlgorithm = .rsaEncryptionRaw
    var error: Unmanaged<CFError>?
    return SecKeyCreateEncryptedData(pubKey, algorithm, plaintext as CFData, &error) as Data?
}

func encryptRSAOAEP(pubKey: SecKey, plaintext: Data) -> Data? {
    // ok: vygl.swift.swift-crypto.weak-rsa-padding
    let algorithm: SecKeyAlgorithm = .rsaEncryptionOAEPSHA256
    var error: Unmanaged<CFError>?
    return SecKeyCreateEncryptedData(pubKey, algorithm, plaintext as CFData, &error) as Data?
}
