import Foundation

class ShellRunner {
    func runViaShArray(_ userCmd: String) throws {
        let p = Process()
        p.executableURL = URL(fileURLWithPath: "/bin/sh")
        // ruleid: vygl.swift.swift-command-injection.process-shell-string
        p.arguments = ["/bin/sh", "-c", userCmd]
        try p.run()
    }

    func runViaBashArray(_ userCmd: String) throws {
        let p = Process()
        // ruleid: vygl.swift.swift-command-injection.process-shell-string
        p.arguments = ["/bin/bash", "-c", "echo \(userCmd)"]
        try p.run()
    }

    func runViaDashCOnly(_ userCmd: String) throws {
        let p = Process()
        // ruleid: vygl.swift.swift-command-injection.process-shell-string
        p.launchPath = "/bin/zsh"
        // ruleid: vygl.swift.swift-command-injection.process-shell-string
        p.arguments = ["-c", userCmd]
        p.launch()
    }

    func runViaLaunchPathShell() throws {
        let p = Process()
        // ruleid: vygl.swift.swift-command-injection.process-shell-string
        p.launchPath = "/bin/sh"
        p.launch()
    }

    func runViaLaunchedProcess(_ userCmd: String) {
        // ruleid: vygl.swift.swift-command-injection.process-shell-string
        let t = Process.launchedProcess(launchPath: "/bin/bash", arguments: ["-c", userCmd])
        _ = t
    }

    // Direct executable, no shell wrapper: safe.
    func safeDirectExecutable() throws {
        let p = Process()
        p.launchPath = "/usr/bin/git"
        // ok: vygl.swift.swift-command-injection.process-shell-string
        p.arguments = ["status", "--short"]
        try p.run()
    }
}
