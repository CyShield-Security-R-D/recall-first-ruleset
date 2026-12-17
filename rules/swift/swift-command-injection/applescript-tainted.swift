import Foundation

class AppleScriptRunner {
    func viaSourceInit(_ req: URLRequest) {
        let name = req.value(forHTTPHeaderField: "X-Name") ?? ""
        // ruleid: vygl.swift.swift-command-injection.applescript-tainted
        let script = NSAppleScript(source: "do shell script \"echo \(name)\"")
        _ = script
    }

    func viaExecute(_ url: URL) {
        let body = url.query ?? ""
        // ruleid: vygl.swift.swift-command-injection.applescript-tainted
        let s = NSAppleScript(source: "do shell script \"\(body)\"")!
        var err: NSDictionary?
        // ruleid: vygl.swift.swift-command-injection.applescript-tainted
        s.executeAndReturnError(&err)
    }

    func viaUserScriptTask() throws {
        let path = UserDefaults.standard.string(forKey: "scriptPath") ?? ""
        let u = URL(fileURLWithPath: path)
        // ruleid: vygl.swift.swift-command-injection.applescript-tainted
        let task = try NSUserAppleScriptTask(url: u)
        _ = task
    }

    func viaUserScriptTaskGeneric() throws {
        let path = CommandLine.arguments[1]
        let u = URL(fileURLWithPath: path)
        // ruleid: vygl.swift.swift-command-injection.applescript-tainted
        let task = try NSUserScriptTask(url: u)
        _ = task
    }

    // Constant, hard-coded script body: safe.
    func viaStaticScript() {
        // ok: vygl.swift.swift-command-injection.applescript-tainted
        let s = NSAppleScript(source: "tell application \"Finder\" to activate")
        _ = s
    }

    // Safe: `.userInput` on a trusted config object is NOT request data. The deleted
    // naming-convention pseudo-source ($X.userInput) used to false-positive here.
    func trustedConfig(_ cfg: ScriptConfig) {
        let body = cfg.userInput
        // ok: vygl.swift.swift-command-injection.applescript-tainted
        let s = NSAppleScript(source: "do shell script \"\(body)\"")
        _ = s
    }
}
