pragma solidity ^0.8.0;

contract Wallet {
    address public owner;

    function transferTo(address payable dest, uint256 amount) public {
        // ruleid: vygl.solidity.access-arithmetic.tx-origin-authentication
        require(tx.origin == owner, "not owner");
        dest.transfer(amount);
    }

    function setOwner(address newOwner) public {
        // ruleid: vygl.solidity.access-arithmetic.tx-origin-authentication
        if (tx.origin != owner) {
            revert("denied");
        }
        owner = newOwner;
    }

    function reversedCompare(address newOwner) public {
        // ruleid: vygl.solidity.access-arithmetic.tx-origin-authentication
        require(owner == tx.origin, "not owner");
        owner = newOwner;
    }

    function compoundCondition() public view returns (bool) {
        // ruleid: vygl.solidity.access-arithmetic.tx-origin-authentication
        return tx.origin == owner && msg.sender != address(0);
    }

    function assertAuth() public view {
        // ruleid: vygl.solidity.access-arithmetic.tx-origin-authentication
        assert(tx.origin == owner);
    }

    function ternaryAuth() public view returns (uint256) {
        // ruleid: vygl.solidity.access-arithmetic.tx-origin-authentication
        return tx.origin == owner ? 1 : 0;
    }

    function captureOrigin() public {
        // ruleid: vygl.solidity.access-arithmetic.tx-origin-authentication
        address caller = tx.origin;
        owner = caller;
    }

    function safeTransfer(address payable dest, uint256 amount) public {
        // ok: vygl.solidity.access-arithmetic.tx-origin-authentication
        require(msg.sender == owner, "not owner");
        dest.transfer(amount);
    }

    function noAuth(uint256 a, uint256 b) public pure returns (uint256) {
        // ok: vygl.solidity.access-arithmetic.tx-origin-authentication
        return a + b;
    }

    // The is-EOA guard (caller is not a contract) is an intentional, legitimate
    // use of tx.origin and must NOT be flagged.
    function onlyEOA() public view {
        // ok: vygl.solidity.access-arithmetic.tx-origin-authentication
        require(tx.origin == msg.sender, "no contracts");
    }

    function onlyEOAReversed() public view {
        // ok: vygl.solidity.access-arithmetic.tx-origin-authentication
        require(msg.sender == tx.origin, "no contracts");
    }
}
