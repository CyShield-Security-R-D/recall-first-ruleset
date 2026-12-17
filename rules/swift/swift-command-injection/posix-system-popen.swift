import Foundation
#if canImport(Glibc)
import Glibc
#else
import Darwin
#endif

class PosixRunner {
    func runSystem(_ req: URLRequest) {
        let cmd = req.value(forHTTPHeaderField: "X-Cmd") ?? ""
        // ruleid: vygl.swift.swift-command-injection.posix-system-popen
        system(cmd)
    }

    func runSystemInterpolated() {
        let host = UserDefaults.standard.string(forKey: "host") ?? ""
        // ruleid: vygl.swift.swift-command-injection.posix-system-popen
        system("ping -c1 \(host)")
    }

    func runPopen(_ url: URL) {
        let q = url.query ?? ""
        // ruleid: vygl.swift.swift-command-injection.posix-system-popen
        let fp = popen("ls \(q)", "r")
        _ = fp
    }

    func runDarwinSystem() {
        let args = CommandLine.arguments
        // ruleid: vygl.swift.swift-command-injection.posix-system-popen
        Darwin.system(args[1])
    }

    // Hard-coded constant command, no taint: safe.
    func runStatic() {
        // ok: vygl.swift.swift-command-injection.posix-system-popen
        system("/usr/bin/uptime")
    }

    // Safe: `.userInput` on a trusted config object is NOT request data. The deleted
    // naming-convention pseudo-source ($X.userInput) used to false-positive here.
    func runTrustedConfig(_ cfg: ToolConfig) {
        let cmd = cfg.userInput
        // ok: vygl.swift.swift-command-injection.posix-system-popen
        system(cmd)
    }
}
