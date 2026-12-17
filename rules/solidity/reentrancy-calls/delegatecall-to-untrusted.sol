// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract Proxy {
    address public immutable trustedLib;

    constructor(address lib) {
        trustedLib = lib;
    }

    // Vulnerable: target of delegatecall comes straight from a function argument.
    function execute(address impl, bytes calldata data) external {
        // ruleid: vygl.solidity.reentrancy-calls.delegatecall-to-untrusted
        (bool ok, ) = impl.delegatecall(data);
        require(ok, "delegatecall failed");
    }

    // Vulnerable: target decoded directly from caller-supplied calldata.
    function dispatch(bytes calldata blob) external {
        address impl = abi.decode(blob, (address));
        // ruleid: vygl.solidity.reentrancy-calls.delegatecall-to-untrusted
        (bool ok, ) = impl.delegatecall(blob);
        require(ok, "delegatecall failed");
    }

    // Vulnerable: legacy callcode to a caller-supplied address.
    function legacy(address impl, bytes calldata data) external {
        // ruleid: vygl.solidity.reentrancy-calls.delegatecall-to-untrusted
        (bool ok, ) = impl.callcode(data);
        require(ok, "callcode failed");
    }

    // Vulnerable: single-parameter address target.
    function single(address impl) external {
        // ruleid: vygl.solidity.reentrancy-calls.delegatecall-to-untrusted
        impl.delegatecall(abi.encodeWithSignature("foo()"));
    }

    // Safe: delegatecall always targets a fixed, immutable trusted library.
    function run(bytes calldata data) external {
        // ok: vygl.solidity.reentrancy-calls.delegatecall-to-untrusted
        (bool ok, ) = trustedLib.delegatecall(data);
        require(ok, "delegatecall failed");
    }

    // Safe: internal library primitive — the trust decision is the caller's,
    // like OZ Address.functionDelegateCall. Not an attacker entry point.
    function _delegate(address target, bytes memory data) internal returns (bool) {
        // ok: vygl.solidity.reentrancy-calls.delegatecall-to-untrusted
        (bool ok, ) = target.delegatecall(data);
        return ok;
    }
}
