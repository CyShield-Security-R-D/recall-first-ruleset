import CommonCrypto
import CryptoKit
import Foundation

func md5Digest(data: Data) {
    var digest = [UInt8](repeating: 0, count: Int(CC_MD5_DIGEST_LENGTH))
    // ruleid: vygl.swift.swift-crypto.weak-hash
    CC_MD5([UInt8](data), CC_LONG(data.count), &digest)
}

func sha1Digest(data: Data) {
    var digest = [UInt8](repeating: 0, count: Int(CC_SHA1_DIGEST_LENGTH))
    // ruleid: vygl.swift.swift-crypto.weak-hash
    CC_SHA1([UInt8](data), CC_LONG(data.count), &digest)
}

func cryptoKitMD5(data: Data) -> String {
    // ruleid: vygl.swift.swift-crypto.weak-hash
    let h = Insecure.MD5.hash(data: data)
    return h.map { String(format: "%02x", $0) }.joined()
}

func sha256Digest(data: Data) {
    var digest = [UInt8](repeating: 0, count: Int(CC_SHA256_DIGEST_LENGTH))
    // ok: vygl.swift.swift-crypto.weak-hash
    CC_SHA256([UInt8](data), CC_LONG(data.count), &digest)
}

func cryptoKitSHA256(data: Data) -> SHA256.Digest {
    // ok: vygl.swift.swift-crypto.weak-hash
    return SHA256.hash(data: data)
}
