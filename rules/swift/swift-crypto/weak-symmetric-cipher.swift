import CommonCrypto
import Foundation

func encryptDES(key: Data, dataIn: Data) {
    var out = Data(count: dataIn.count + kCCBlockSizeDES)
    // ruleid: vygl.swift.swift-crypto.weak-symmetric-cipher
    CCCrypt(CCOperation(kCCEncrypt), CCAlgorithm(kCCAlgorithmDES),
            CCOptions(kCCOptionPKCS7Padding), [UInt8](key), key.count,
            nil, [UInt8](dataIn), dataIn.count, &out, out.count, nil)
}

func encrypt3DES(key: Data, dataIn: Data) {
    // ruleid: vygl.swift.swift-crypto.weak-symmetric-cipher
    let alg = CCAlgorithm(kCCAlgorithm3DES)
    _ = alg
}

func encryptRC4(key: Data) {
    // ruleid: vygl.swift.swift-crypto.weak-symmetric-cipher
    let alg = CCAlgorithm(kCCAlgorithmRC4)
    _ = alg
}

func encryptAES(key: Data, dataIn: Data) {
    var out = Data(count: dataIn.count + kCCBlockSizeAES128)
    // ok: vygl.swift.swift-crypto.weak-symmetric-cipher
    CCCrypt(CCOperation(kCCEncrypt), CCAlgorithm(kCCAlgorithmAES),
            CCOptions(kCCOptionPKCS7Padding), [UInt8](key), key.count,
            nil, [UInt8](dataIn), dataIn.count, &out, out.count, nil)
}
