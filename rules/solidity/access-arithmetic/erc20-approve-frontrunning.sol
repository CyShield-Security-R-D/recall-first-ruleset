pragma solidity ^0.8.0;

contract Token {
    mapping(address => mapping(address => uint256)) public allowance;

    // ruleid: vygl.solidity.access-arithmetic.erc20-approve-frontrunning
    function approve(address spender, uint256 value) public returns (bool) {
        allowance[msg.sender][spender] = value;
        return true;
    }

    function increaseAllowance(address spender, uint256 added) public returns (bool) {
        allowance[msg.sender][spender] += added;
        return true;
    }
}

contract SafeToken {
    mapping(address => mapping(address => uint256)) public allowance;

    // ok: vygl.solidity.access-arithmetic.erc20-approve-frontrunning
    function approve(address spender, uint256 value) public returns (bool) {
        require(allowance[msg.sender][spender] == 0 || value == 0, "unsafe approve");
        allowance[msg.sender][spender] = value;
        return true;
    }
}
