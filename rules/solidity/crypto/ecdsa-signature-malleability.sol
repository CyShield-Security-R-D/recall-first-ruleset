pragma solidity ^0.8.19;

contract VoucherDesk {
    address public issuer;
    mapping(bytes32 => bool) public spent;
    uint256 constant HALF_ORDER = 0x7FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF5D576E7357A4501DDFE92F46681B20A0;

    function redeem(bytes32 voucher, uint8 v, bytes32 r, bytes32 s) external {
        bytes32 sigId = keccak256(abi.encodePacked(r, s, v));
        require(!spent[sigId], "voucher used");
        // ruleid: vygl.solidity.crypto.ecdsa-signature-malleability
        address who = ecrecover(voucher, v, r, s);
        require(who == issuer, "not issuer");
        spent[sigId] = true;
    }

    function signerOf(bytes32 voucher, bytes memory sig) public pure returns (address) {
        bytes32 r;
        bytes32 s;
        uint8 v;
        assembly {
            r := mload(add(sig, 32))
            s := mload(add(sig, 64))
            v := byte(0, mload(add(sig, 96)))
        }
        // ruleid: vygl.solidity.crypto.ecdsa-signature-malleability
        return ecrecover(voucher, v, r, s);
    }

    function redeemStrict(bytes32 voucher, uint8 v, bytes32 r, bytes32 s) external {
        require(uint256(s) <= HALF_ORDER, "high-s signature");
        require(v == 27 || v == 28, "bad recovery id");
        // ok: vygl.solidity.crypto.ecdsa-signature-malleability
        address who = ecrecover(voucher, v, r, s);
        require(who == issuer, "not issuer");
        spent[voucher] = true;
    }

    function signerOfStrict(bytes32 voucher, uint8 v, bytes32 r, bytes32 s) public pure returns (address) {
        if (uint256(s) > HALF_ORDER) {
            revert("high-s signature");
        }
        // ok: vygl.solidity.crypto.ecdsa-signature-malleability
        return ecrecover(voucher, v, r, s);
    }

    function redeemWithLibrary(bytes32 voucher, bytes calldata sig) external {
        // ok: vygl.solidity.crypto.ecdsa-signature-malleability
        require(ECDSA.recover(voucher, sig) == issuer, "not issuer");
        spent[voucher] = true;
    }
}
