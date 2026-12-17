import Foundation

class Runner {
    var inputField: String = ""

    // Each sink variant gets a tainted source feeding it.

    func viaExecutableURL(_ req: URLRequest) {
        let exe = req.value(forHTTPHeaderField: "X-Cmd") ?? ""
        let p = Process()
        // ruleid: vygl.swift.swift-command-injection.process-tainted-arguments
        p.executableURL = URL(fileURLWithPath: exe)
        try? p.run()
    }

    func viaLaunchPath() {
        let exe = UserDefaults.standard.string(forKey: "tool") ?? ""
        let p = Process()
        // ruleid: vygl.swift.swift-command-injection.process-tainted-arguments
        p.launchPath = exe
        p.launch()
    }

    func viaArguments() {
        let args = CommandLine.arguments
        let p = Process()
        p.launchPath = "/bin/ls"
        // ruleid: vygl.swift.swift-command-injection.process-tainted-arguments
        p.arguments = args
        p.launch()
    }

    func viaCurrentDirectory(_ url: URL) {
        let dir = url.query ?? ""
        let p = Process()
        // ruleid: vygl.swift.swift-command-injection.process-tainted-arguments
        p.currentDirectoryPath = dir
        p.launch()
    }

    func viaLaunchedProcess() {
        let env = ProcessInfo.processInfo.environment["CMD"] ?? ""
        // ruleid: vygl.swift.swift-command-injection.process-tainted-arguments
        let t = Process.launchedProcess(launchPath: env, arguments: [])
        _ = t
    }

    func viaRunStatic() throws {
        let exe = ProcessInfo.processInfo.arguments[1]
        // ruleid: vygl.swift.swift-command-injection.process-tainted-arguments
        try Process.run(URL(fileURLWithPath: exe), arguments: [])
    }

    // Hard-coded executable + hard-coded args: not tainted.
    func safeHardcoded() throws {
        let p = Process()
        // ok: vygl.swift.swift-command-injection.process-tainted-arguments
        p.executableURL = URL(fileURLWithPath: "/usr/bin/sw_vers")
        p.arguments = ["-productVersion"]
        try p.run()
    }

    // Safe: `.userInput` on a trusted config object is NOT request data. The deleted
    // naming-convention pseudo-source ($X.userInput) used to false-positive here.
    func viaTrustedConfig(_ cfg: ToolConfig) {
        let exe = cfg.userInput
        let p = Process()
        // ok: vygl.swift.swift-command-injection.process-tainted-arguments
        p.launchPath = exe
        p.launch()
    }
}
