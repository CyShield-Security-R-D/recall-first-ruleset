// ruleid: vygl.solidity.access-arithmetic.integer-overflow-no-safemath
pragma solidity ^0.7.6;

library SafeMath {
    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        require(c >= a, "overflow");
        return c;
    }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b <= a, "underflow");
        return a - b;
    }
}

contract Token {
    using SafeMath for uint256;
    mapping(address => uint256) public balances;
    uint256 public totalSupply;

    // The rule fires once, on the sub-0.8.0 pragma line above. The individual
    // arithmetic statements below are NOT match sites, so they are annotated ok
    // to document that the finding is version-scoped, not per-expression.
    function transfer(address to, uint256 amount) public {
        // ok: vygl.solidity.access-arithmetic.integer-overflow-no-safemath
        balances[msg.sender] -= amount;
        // ok: vygl.solidity.access-arithmetic.integer-overflow-no-safemath
        balances[to] += amount;
    }

    function mint(address to, uint256 amount) public {
        // ok: vygl.solidity.access-arithmetic.integer-overflow-no-safemath
        totalSupply += amount;
    }
}
