import Foundation

class ATSConfig {

    func disableATS() {
        var ats = [String: Any]()
        // ruleid: vygl.swift.ios.ats-arbitrary-loads
        ats["NSAllowsArbitraryLoads"] = true
    }

    func disableWebATS() {
        var ats = [String: Any]()
        // ruleid: vygl.swift.ios.ats-arbitrary-loads
        ats["NSAllowsArbitraryLoadsInWebContent"] = true
    }

    func allowInsecureException() {
        var exception = [String: Any]()
        // ruleid: vygl.swift.ios.ats-arbitrary-loads
        exception["NSExceptionAllowsInsecureHTTPLoads"] = true
    }

    func scopedException() {
        var exception = [String: Any]()
        // ok: vygl.swift.ios.ats-arbitrary-loads
        exception["NSExceptionAllowsInsecureHTTPLoads"] = false
    }
}
