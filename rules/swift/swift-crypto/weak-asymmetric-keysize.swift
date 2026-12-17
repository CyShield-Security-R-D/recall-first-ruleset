import Foundation
import Security

func generateWeakRSA() -> SecKey? {
    let attributes: [String: Any] = [
        kSecAttrKeyType as String: kSecAttrKeyTypeRSA,
        // ruleid: vygl.swift.swift-crypto.weak-asymmetric-keysize
        kSecAttrKeySizeInBits as String: 1024
    ]
    var error: Unmanaged<CFError>?
    return SecKeyCreateRandomKey(attributes as CFDictionary, &error)
}

func generateTinyRSA() -> SecKey? {
    let attributes: [String: Any] = [
        kSecAttrKeyType as String: kSecAttrKeyTypeRSA,
        // ruleid: vygl.swift.swift-crypto.weak-asymmetric-keysize
        kSecAttrKeySizeInBits as String: 512
    ]
    var error: Unmanaged<CFError>?
    return SecKeyCreateRandomKey(attributes as CFDictionary, &error)
}

func generateStrongRSA() -> SecKey? {
    let attributes: [String: Any] = [
        kSecAttrKeyType as String: kSecAttrKeyTypeRSA,
        // ok: vygl.swift.swift-crypto.weak-asymmetric-keysize
        kSecAttrKeySizeInBits as String: 3072
    ]
    var error: Unmanaged<CFError>?
    return SecKeyCreateRandomKey(attributes as CFDictionary, &error)
}
