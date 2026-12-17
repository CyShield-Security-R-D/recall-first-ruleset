pragma solidity ^0.8.0;

contract Ownable {
    address public owner;
    address public admin;

    modifier onlyOwner() {
        require(msg.sender == owner, "not owner");
        _;
    }

    // ruleid: vygl.solidity.access-arithmetic.missing-zero-address-check
    function transferOwnership(address newOwner) public onlyOwner {
        owner = newOwner;
    }

    // ruleid: vygl.solidity.access-arithmetic.missing-zero-address-check
    function setAdmin(address newAdmin) external {
        admin = newAdmin;
    }

    // ok: vygl.solidity.access-arithmetic.missing-zero-address-check
    function transferOwnershipSafe(address newOwner) public onlyOwner {
        require(newOwner != address(0), "zero address");
        owner = newOwner;
    }
}
