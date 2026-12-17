// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract Executor {
    address public immutable target;

    constructor(address t) {
        target = t;
    }

    // Vulnerable: caller fully controls the calldata sent to the target.
    function invoke(bytes calldata data) external {
        // ruleid: vygl.solidity.reentrancy-calls.user-controlled-calldata
        (bool ok, ) = target.call(data);
        require(ok, "failed");
    }

    // Vulnerable: caller-controlled calldata via delegatecall.
    function run(bytes memory data) external {
        // ruleid: vygl.solidity.reentrancy-calls.user-controlled-calldata
        (bool ok, ) = target.delegatecall(data);
        require(ok, "failed");
    }

    // Safe: calldata is built internally from a fixed selector.
    function setValue(uint256 v) external {
        bytes memory data = abi.encodeWithSignature("store(uint256)", v);
        // ok: vygl.solidity.reentrancy-calls.user-controlled-calldata
        (bool ok, ) = target.call(data);
        require(ok, "failed");
    }
}
