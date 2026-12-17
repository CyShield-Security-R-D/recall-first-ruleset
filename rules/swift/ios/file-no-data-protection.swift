import Foundation

class SensitiveFileStore {
    let fm = FileManager.default

    func writeNoProtection(_ secret: Data, to url: URL) throws {
        // ruleid: vygl.swift.ios.file-no-data-protection
        try fm.setAttributes([FileAttributeKey.protectionKey: FileProtectionType.none], ofItemAtPath: url.path)
    }

    func protectionConstant() -> FileProtectionType {
        // ruleid: vygl.swift.ios.file-no-data-protection
        return FileProtectionType.none
    }

    func writeWithoutOverwriting(_ secret: Data, to url: URL) throws {
        // ruleid: vygl.swift.ios.file-no-data-protection
        try secret.write(to: url, options: .withoutOverwriting)
    }

    func writeProtected(_ secret: Data, to url: URL) throws {
        // ok: vygl.swift.ios.file-no-data-protection
        try secret.write(to: url, options: .completeFileProtection)
    }

    func setCompleteProtection(at url: URL) throws {
        // ok: vygl.swift.ios.file-no-data-protection
        try fm.setAttributes([FileAttributeKey.protectionKey: FileProtectionType.complete], ofItemAtPath: url.path)
    }
}
