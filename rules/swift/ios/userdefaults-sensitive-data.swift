import Foundation

class SessionManager {
    let defaults = UserDefaults.standard

    func persistAuth(token: String, password: String) {
        // ruleid: vygl.swift.ios.userdefaults-sensitive-data
        UserDefaults.standard.set(token, forKey: "auth_token")
        // ruleid: vygl.swift.ios.userdefaults-sensitive-data
        defaults.set(password, forKey: "user_password")
    }

    func persistApiKey(_ key: String) {
        // ruleid: vygl.swift.ios.userdefaults-sensitive-data
        defaults.set(key, forKey: "serviceApiKey")
    }

    func persistPreferences(theme: String, lastTab: Int) {
        // ok: vygl.swift.ios.userdefaults-sensitive-data
        defaults.set(theme, forKey: "ui_theme")
        // ok: vygl.swift.ios.userdefaults-sensitive-data
        defaults.set(lastTab, forKey: "last_selected_tab")
    }
}
