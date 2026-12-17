import Foundation
import Security

class TokenStore {

    func saveTokenInsecure(_ token: Data) {
        let query: [String: Any] = [
            kSecClass as String: kSecClassGenericPassword,
            kSecAttrAccount as String: "auth_token",
            kSecValueData as String: token,
            // ruleid: vygl.swift.ios.keychain-weak-accessibility
            kSecAttrAccessible as String: kSecAttrAccessibleAlways,
        ]
        SecItemAdd(query as CFDictionary, nil)
    }

    func saveTokenDeviceOnlyButAlways(_ token: Data) {
        let query: [String: Any] = [
            kSecValueData as String: token,
            // ruleid: vygl.swift.ios.keychain-weak-accessibility
            kSecAttrAccessible as String: kSecAttrAccessibleAlwaysThisDeviceOnly,
        ]
        SecItemAdd(query as CFDictionary, nil)
    }

    func saveTokenSecure(_ token: Data) {
        let query: [String: Any] = [
            kSecValueData as String: token,
            // ok: vygl.swift.ios.keychain-weak-accessibility
            kSecAttrAccessible as String: kSecAttrAccessibleWhenUnlockedThisDeviceOnly,
        ]
        SecItemAdd(query as CFDictionary, nil)
    }
}
