import CommonCrypto
import Foundation

func encryptECB(key: Data, dataIn: Data) {
    var out = Data(count: dataIn.count + kCCBlockSizeAES128)
    // ruleid: vygl.swift.swift-crypto.ecb-mode
    let options = CCOptions(kCCOptionECBMode | kCCOptionPKCS7Padding)
    CCCrypt(CCOperation(kCCEncrypt), CCAlgorithm(kCCAlgorithmAES),
            options, [UInt8](key), key.count, nil,
            [UInt8](dataIn), dataIn.count, &out, out.count, nil)
}

func optionsECB() {
    // ruleid: vygl.swift.swift-crypto.ecb-mode
    let opts = CCOptions(kCCOptionECBMode)
    _ = opts
}

func encryptCBC(key: Data, iv: Data, dataIn: Data) {
    var out = Data(count: dataIn.count + kCCBlockSizeAES128)
    // ok: vygl.swift.swift-crypto.ecb-mode
    CCCrypt(CCOperation(kCCEncrypt), CCAlgorithm(kCCAlgorithmAES),
            CCOptions(kCCOptionPKCS7Padding),
            [UInt8](key), key.count, [UInt8](iv),
            [UInt8](dataIn), dataIn.count, &out, out.count, nil)
}
