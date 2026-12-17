pragma solidity ^0.8.0;

contract Signer {
    // ruleid: vygl.solidity.access-arithmetic.hardcoded-private-key
    bytes32 constant privateKey = 0x4c0883a69102937d6231471b5dbb6204fe512961708279a4cd1b9b1a3eaee5db;

    // ruleid: vygl.solidity.access-arithmetic.hardcoded-private-key
    bytes32 constant secretKey = 0xdeadbeefcafebabe1234567890abcdef1234567890abcdef1234567890abcdef;

    address public signer;

    // ok: vygl.solidity.access-arithmetic.hardcoded-private-key
    function setSigner(address _signer) external {
        signer = _signer;
    }
}
