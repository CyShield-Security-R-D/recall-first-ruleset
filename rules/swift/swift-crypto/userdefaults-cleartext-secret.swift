import Foundation
import Security

final class AccountStore {
    private let prefs = UserDefaults.standard

    func finishSignIn(refreshToken: String, displayName: String) {
        // ruleid: vygl.swift.swift-crypto.userdefaults-cleartext-secret
        UserDefaults.standard.set(refreshToken, forKey: "sync.refresh")
        // ok: vygl.swift.swift-crypto.userdefaults-cleartext-secret
        prefs.set(displayName, forKey: "profile.displayName")
    }

    func rememberVault(passphrase: String) {
        // ruleid: vygl.swift.swift-crypto.userdefaults-cleartext-secret
        prefs.set(passphrase, forKey: "vault.unlock")
    }

    func seedDebugBuild() {
        // ruleid: vygl.swift.swift-crypto.userdefaults-cleartext-secret
        prefs.set("pk_test_9f2c1e77ab40", forKey: "payments.apiKey")
    }

    func rememberPreferences(darkMode: Bool, lastTab: Int) {
        // ok: vygl.swift.swift-crypto.userdefaults-cleartext-secret
        prefs.set(darkMode, forKey: "ui.darkMode")
        // ok: vygl.swift.swift-crypto.userdefaults-cleartext-secret
        UserDefaults.standard.set(lastTab, forKey: "ui.lastTab")
        // ok: vygl.swift.swift-crypto.userdefaults-cleartext-secret
        prefs.set("en_GB", forKey: "ui.locale")
    }

    func storeInKeychain(passphrase: String) {
        let item: [String: Any] = [
            kSecClass as String: kSecClassGenericPassword,
            kSecAttrAccount as String: "vault",
            kSecValueData as String: Data(passphrase.utf8),
        ]
        // ok: vygl.swift.swift-crypto.userdefaults-cleartext-secret
        SecItemAdd(item as CFDictionary, nil)
    }
}
