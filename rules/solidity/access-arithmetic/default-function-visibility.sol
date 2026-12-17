// ruleid: vygl.solidity.access-arithmetic.default-function-visibility
pragma solidity ^0.4.24;

contract Bank {
    address owner;
    mapping(address => uint) balances;

    // The rule fires once, on the sub-0.5.0 pragma line above, where omitting a
    // visibility specifier silently defaults to public. The bare-visibility
    // functions below are annotated ok because the finding is version-scoped to
    // the pragma, not reported per function.
    function setBalance(address user, uint amount) {
        // ok: vygl.solidity.access-arithmetic.default-function-visibility
        balances[user] = amount;
    }

    function deposit() public payable {
        // ok: vygl.solidity.access-arithmetic.default-function-visibility
        balances[msg.sender] += msg.value;
    }
}
