import CommonCrypto
import Foundation

func deriveKeyMD5(password: String, salt: [UInt8]) {
    var derived = [UInt8](repeating: 0, count: 32)
    // ruleid: vygl.swift.swift-crypto.weak-pbkdf2
    let prf = CCPseudoRandomAlgorithm(kCCPRFHmacAlgMD5)
    CCKeyDerivationPBKDF(CCPBKDFAlgorithm(kCCPBKDF2), password, password.count,
                         salt, salt.count, prf,
                         10000, &derived, derived.count)
}

func deriveKeyLowIters(password: String, salt: [UInt8]) {
    var derived = [UInt8](repeating: 0, count: 32)
    let prf = CCPseudoRandomAlgorithm(kCCPRFHmacAlgSHA256)
    // ruleid: vygl.swift.swift-crypto.weak-pbkdf2
    let rounds: UInt32 = 100
    CCKeyDerivationPBKDF(CCPBKDFAlgorithm(kCCPBKDF2), password, password.count,
                         salt, salt.count, prf,
                         rounds, &derived, derived.count)
}

func deriveKeyStrong(password: String, salt: [UInt8]) {
    var derived = [UInt8](repeating: 0, count: 32)
    let prf = CCPseudoRandomAlgorithm(kCCPRFHmacAlgSHA256)
    // ok: vygl.swift.swift-crypto.weak-pbkdf2
    let rounds: UInt32 = 210000
    CCKeyDerivationPBKDF(CCPBKDFAlgorithm(kCCPBKDF2), password, password.count,
                         salt, salt.count, prf,
                         rounds, &derived, derived.count)
}
