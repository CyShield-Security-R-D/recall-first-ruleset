import CommonCrypto
import CryptoKit
import Foundation

func encryptCBCStaticIV(key: Data, dataIn: Data) {
    // ruleid: vygl.swift.swift-crypto.static-iv
    let iv: [UInt8] = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    var out = Data(count: dataIn.count + kCCBlockSizeAES128)
    CCCrypt(CCOperation(kCCEncrypt), CCAlgorithm(kCCAlgorithmAES),
            CCOptions(kCCOptionPKCS7Padding), [UInt8](key), key.count, iv,
            [UInt8](dataIn), dataIn.count, &out, out.count, nil)
}

func literalNonce() {
    // ruleid: vygl.swift.swift-crypto.static-iv
    let nonce = "fixed-nonce-value"
    _ = nonce
}

func gcmStaticNonce(key: SymmetricKey, data: Data) throws {
    // ruleid: vygl.swift.swift-crypto.static-iv
    let nonce = try AES.GCM.Nonce(data: Data("000000000000".utf8))
    _ = try AES.GCM.seal(data, using: key, nonce: nonce)
}

func encryptCBCRandomIV(key: Data, dataIn: Data) {
    var iv = [UInt8](repeating: 0, count: kCCBlockSizeAES128)
    // ok: vygl.swift.swift-crypto.static-iv
    _ = SecRandomCopyBytes(kSecRandomDefault, iv.count, &iv)
    var out = Data(count: dataIn.count + kCCBlockSizeAES128)
    CCCrypt(CCOperation(kCCEncrypt), CCAlgorithm(kCCAlgorithmAES),
            CCOptions(kCCOptionPKCS7Padding), [UInt8](key), key.count, iv,
            [UInt8](dataIn), dataIn.count, &out, out.count, nil)
}

func gcmRandomNonce(key: SymmetricKey, data: Data) throws {
    // ok: vygl.swift.swift-crypto.static-iv
    let sealed = try AES.GCM.seal(data, using: key)
    _ = sealed
}
