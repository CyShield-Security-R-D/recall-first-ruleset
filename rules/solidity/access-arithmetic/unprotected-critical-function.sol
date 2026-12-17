pragma solidity ^0.7.0;

contract Vault {
    address public owner;
    mapping(address => uint256) public balances;

    modifier onlyOwner() {
        require(msg.sender == owner, "not owner");
        _;
    }

    // ruleid: vygl.solidity.access-arithmetic.unprotected-critical-function
    function withdraw(uint256 amount) public {
        msg.sender.transfer(amount);
    }

    // ruleid: vygl.solidity.access-arithmetic.unprotected-critical-function
    function setOwner(address newOwner) external {
        owner = newOwner;
    }

    // ruleid: vygl.solidity.access-arithmetic.unprotected-critical-function
    function mint(address to, uint256 amount) public {
        balances[to] += amount;
    }

    // ruleid: vygl.solidity.access-arithmetic.unprotected-critical-function
    function upgradeTo(address impl) external {
        owner = impl;
    }

    // ruleid: vygl.solidity.access-arithmetic.unprotected-critical-function
    function setMinter(address m) public {
        owner = m;
    }

    // ruleid: vygl.solidity.access-arithmetic.unprotected-critical-function
    function sweep(address token) external {
        balances[token] = 0;
    }

    // ok: vygl.solidity.access-arithmetic.unprotected-critical-function
    function transferOwnership(address newOwner) public onlyOwner {
        owner = newOwner;
    }

    // ok: vygl.solidity.access-arithmetic.unprotected-critical-function
    function pause() external {
        require(msg.sender == owner, "not owner");
    }

    // ok: vygl.solidity.access-arithmetic.unprotected-critical-function
    function burn(uint256 amount) public {
        require(owner == msg.sender, "not owner");
        balances[msg.sender] -= amount;
    }

    // ok: vygl.solidity.access-arithmetic.unprotected-critical-function
    function setFee(uint256 f) external onlyOwner {
        owner = address(uint160(f));
    }
}
