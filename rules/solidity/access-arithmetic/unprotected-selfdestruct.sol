pragma solidity ^0.7.0;

contract Destructible {
    address public owner;

    modifier onlyOwner() {
        require(msg.sender == owner, "not owner");
        _;
    }

    modifier onlyAdmin() {
        require(msg.sender == owner, "not admin");
        _;
    }

    // Vulnerable: no access control whatsoever.
    function kill() public {
        // ruleid: vygl.solidity.access-arithmetic.unprotected-selfdestruct
        selfdestruct(payable(msg.sender));
    }

    function destroy(address payable to) external {
        // ruleid: vygl.solidity.access-arithmetic.unprotected-selfdestruct
        selfdestruct(to);
    }

    function legacyKill() {
        // ruleid: vygl.solidity.access-arithmetic.unprotected-selfdestruct
        suicide(msg.sender);
    }

    // Safe: gated by an onlyOwner modifier.
    function safeKill() public onlyOwner {
        // ok: vygl.solidity.access-arithmetic.unprotected-selfdestruct
        selfdestruct(payable(owner));
    }

    // Safe: gated by a custom auth modifier (not literally onlyOwner).
    function adminKill() external onlyAdmin {
        // ok: vygl.solidity.access-arithmetic.unprotected-selfdestruct
        selfdestruct(payable(owner));
    }

    // Safe: auth modifier among other modifiers (public virtual onlyOwner).
    function govKill() public virtual onlyOwner {
        // ok: vygl.solidity.access-arithmetic.unprotected-selfdestruct
        selfdestruct(payable(owner));
    }

    // Safe: explicit owner check via require before destruction.
    function guardedKill() external {
        require(msg.sender == owner, "not owner");
        // ok: vygl.solidity.access-arithmetic.unprotected-selfdestruct
        selfdestruct(payable(owner));
    }

    // Safe: reversed operand order in the require.
    function reverseGuard() external {
        require(owner == msg.sender, "not owner");
        // ok: vygl.solidity.access-arithmetic.unprotected-selfdestruct
        selfdestruct(payable(owner));
    }

    // Safe: internal helper, not externally reachable.
    function internalKill() internal {
        // ok: vygl.solidity.access-arithmetic.unprotected-selfdestruct
        selfdestruct(payable(owner));
    }
}
