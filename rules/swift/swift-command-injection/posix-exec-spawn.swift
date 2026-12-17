import Foundation
#if canImport(Glibc)
import Glibc
#else
import Darwin
#endif

class ExecRunner {
    func viaExecv(_ req: URLRequest) {
        let path = req.value(forHTTPHeaderField: "X-Exe") ?? ""
        var argv: [UnsafeMutablePointer<CChar>?] = []
        // ruleid: vygl.swift.swift-command-injection.posix-exec-spawn
        execv(path, &argv)
    }

    func viaExecvp() {
        let prog = UserDefaults.standard.string(forKey: "prog") ?? ""
        var argv: [UnsafeMutablePointer<CChar>?] = []
        // ruleid: vygl.swift.swift-command-injection.posix-exec-spawn
        execvp(prog, &argv)
    }

    func viaExecl(_ url: URL) {
        let p = url.query ?? ""
        // ruleid: vygl.swift.swift-command-injection.posix-exec-spawn
        execl(p, p, nil)
    }

    func viaPosixSpawn() {
        let prog = CommandLine.arguments[1]
        var pid: pid_t = 0
        var argv: [UnsafeMutablePointer<CChar>?] = []
        // ruleid: vygl.swift.swift-command-injection.posix-exec-spawn
        posix_spawn(&pid, prog, nil, nil, &argv, nil)
    }

    func viaPosixSpawnp() {
        let prog = ProcessInfo.processInfo.environment["PROG"] ?? ""
        var pid: pid_t = 0
        var argv: [UnsafeMutablePointer<CChar>?] = []
        // ruleid: vygl.swift.swift-command-injection.posix-exec-spawn
        posix_spawnp(&pid, prog, nil, nil, &argv, nil)
    }

    // Hard-coded executable path, no taint: safe.
    func viaExecvStatic() {
        var argv: [UnsafeMutablePointer<CChar>?] = []
        // ok: vygl.swift.swift-command-injection.posix-exec-spawn
        execv("/bin/ls", &argv)
    }

    // Safe: `.userInput` on a trusted config object is NOT request data. The deleted
    // naming-convention pseudo-source ($X.userInput) used to false-positive here.
    func viaTrustedConfig(_ cfg: ToolConfig) {
        let path = cfg.userInput
        var argv: [UnsafeMutablePointer<CChar>?] = []
        // ok: vygl.swift.swift-command-injection.posix-exec-spawn
        execv(path, &argv)
    }
}
