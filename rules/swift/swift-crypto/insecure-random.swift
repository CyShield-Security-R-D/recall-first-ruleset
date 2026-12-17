import Foundation
import Security

func makeSessionToken() -> String {
    // ruleid: vygl.swift.swift-crypto.insecure-random
    let token = arc4random()
    return String(token)
}

func makeOtp() -> UInt32 {
    // ruleid: vygl.swift.swift-crypto.insecure-random
    let otp = arc4random_uniform(1000000)
    return otp
}

func makeNonce() -> Int {
    // ruleid: vygl.swift.swift-crypto.insecure-random
    let nonce = Int.random(in: 0..<Int.max)
    return nonce
}

func makeSalt() -> Int32 {
    // ruleid: vygl.swift.swift-crypto.insecure-random
    let salt = random()
    return Int32(salt)
}

func rollDice() -> UInt32 {
    // ok: vygl.swift.swift-crypto.insecure-random
    return arc4random_uniform(6)
}

func makeSecureToken() -> Data {
    var bytes = [UInt8](repeating: 0, count: 32)
    // ok: vygl.swift.swift-crypto.insecure-random
    _ = SecRandomCopyBytes(kSecRandomDefault, bytes.count, &bytes)
    return Data(bytes)
}
