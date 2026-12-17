import CryptoKit
import Foundation

func encryptWithLiteralKey(plaintext: Data) throws -> Data {
    // ruleid: vygl.swift.swift-crypto.hardcoded-crypto-key
    let key = SymmetricKey(data: Data("0123456789abcdef0123456789abcdef".utf8))
    let sealed = try AES.GCM.seal(plaintext, using: key)
    return sealed.combined!
}

func setupEncryption() {
    // ruleid: vygl.swift.swift-crypto.hardcoded-crypto-key
    let aesKey = "S3cretAESKey_v1_do_not_share"
    _ = aesKey
}

func legacyConfig() {
    // ruleid: vygl.swift.swift-crypto.hardcoded-crypto-key
    let apiSecret: String = "hunter2hunter2hunter2"
    _ = apiSecret
}

func encryptWithLoadedKey(plaintext: Data, keyData: Data) throws -> Data {
    // ok: vygl.swift.swift-crypto.hardcoded-crypto-key
    let key = SymmetricKey(data: keyData)
    let sealed = try AES.GCM.seal(plaintext, using: key)
    return sealed.combined!
}

func dynamicKey() {
    // ok: vygl.swift.swift-crypto.hardcoded-crypto-key
    let key = loadKeyFromKeychain()
    _ = key
}

func loadKeyFromKeychain() -> Data { return Data() }
