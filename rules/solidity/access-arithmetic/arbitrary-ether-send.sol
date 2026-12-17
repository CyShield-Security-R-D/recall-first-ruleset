pragma solidity ^0.8.0;

contract Treasury {
    address public owner;

    function payout(address payable dest, uint256 amount) public {
        // ruleid: vygl.solidity.access-arithmetic.arbitrary-ether-send
        dest.transfer(amount);
    }

    function payoutSend(address payable dest, uint256 amount) external {
        // ruleid: vygl.solidity.access-arithmetic.arbitrary-ether-send
        dest.send(amount);
    }

    // sending to a fixed trusted address is fine
    function payoutOwner(uint256 amount) public {
        // ok: vygl.solidity.access-arithmetic.arbitrary-ether-send
        payable(owner).transfer(amount);
    }

    // Safe: auth-gated — only the owner can direct funds.
    function adminPayout(address payable dest, uint256 amount) external onlyOwner {
        // ok: vygl.solidity.access-arithmetic.arbitrary-ether-send
        dest.transfer(amount);
    }

    // Safe: inline admin authorization check.
    function guardedPayout(address payable dest, uint256 amount) external {
        require(msg.sender == owner, "not admin");
        // ok: vygl.solidity.access-arithmetic.arbitrary-ether-send
        dest.transfer(amount);
    }

    // Safe: internal helper, not attacker-reachable.
    function _pay(address payable dest, uint256 amount) internal {
        // ok: vygl.solidity.access-arithmetic.arbitrary-ether-send
        dest.transfer(amount);
    }

    modifier onlyOwner() {
        require(msg.sender == owner, "not owner");
        _;
    }
}
