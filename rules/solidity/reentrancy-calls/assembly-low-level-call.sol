// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract AsmProxy {
    // Vulnerable: delegatecall executed in raw assembly against a passed-in target.
    function proxy(address impl, bytes calldata data) external {
        assembly {
            calldatacopy(0, 0, calldatasize())
            // ruleid: vygl.solidity.reentrancy-calls.assembly-low-level-call
            let result := delegatecall(gas(), impl, 0, calldatasize(), 0, 0)
            returndatacopy(0, 0, returndatasize())
            switch result
            case 0 { revert(0, returndatasize()) }
            default { return(0, returndatasize()) }
        }
    }

    // Vulnerable: assembly selfdestruct with no guard.
    function destroy(address target) external {
        assembly {
            // ruleid: vygl.solidity.reentrancy-calls.assembly-low-level-call
            selfdestruct(target)
        }
    }

    // Safe: pure arithmetic in assembly, no external operations.
    function add(uint256 a, uint256 b) external pure returns (uint256 c) {
        assembly {
            // ok: vygl.solidity.reentrancy-calls.assembly-low-level-call
            c := add(a, b)
        }
    }
}
