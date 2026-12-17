import CommonCrypto
import Foundation

func encryptCBCNilIV(key: Data, dataIn: Data) {
    var out = Data(count: dataIn.count + kCCBlockSizeAES128)
    // ruleid: vygl.swift.swift-crypto.nil-iv-cbc
    CCCrypt(CCOperation(kCCEncrypt), CCAlgorithm(kCCAlgorithmAES),
            CCOptions(kCCOptionPKCS7Padding), [UInt8](key), key.count, nil,
            [UInt8](dataIn), dataIn.count, &out, out.count, nil)
}

func encryptCBCRealIV(key: Data, iv: [UInt8], dataIn: Data) {
    var out = Data(count: dataIn.count + kCCBlockSizeAES128)
    // ok: vygl.swift.swift-crypto.nil-iv-cbc
    CCCrypt(CCOperation(kCCEncrypt), CCAlgorithm(kCCAlgorithmAES),
            CCOptions(kCCOptionPKCS7Padding), [UInt8](key), key.count, iv,
            [UInt8](dataIn), dataIn.count, &out, out.count, nil)
}
