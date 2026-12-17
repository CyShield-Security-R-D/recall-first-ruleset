// SPDX-License-Identifier: MIT
pragma solidity ^0.4.24;

contract LegacyProxy {
    address public lib;

    // Vulnerable: deprecated callcode against a stored library address.
    function forward(bytes memory data) public {
        // ruleid: vygl.solidity.reentrancy-calls.deprecated-callcode
        bool ok = lib.callcode(data);
        require(ok);
    }

    // Safe: a plain external call, no callcode.
    function ping(address target, bytes memory data) public {
        // ok: vygl.solidity.reentrancy-calls.deprecated-callcode
        (bool ok, ) = target.call(data);
        require(ok);
    }
}
