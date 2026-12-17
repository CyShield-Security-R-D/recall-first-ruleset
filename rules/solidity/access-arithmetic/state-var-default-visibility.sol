pragma solidity ^0.8.0;

contract Storage {
    // ruleid: vygl.solidity.access-arithmetic.state-var-default-visibility
    address owner;

    // ruleid: vygl.solidity.access-arithmetic.state-var-default-visibility
    mapping(address => uint256) balances;

    // ruleid: vygl.solidity.access-arithmetic.state-var-default-visibility
    bytes32 secret;

    // ok: vygl.solidity.access-arithmetic.state-var-default-visibility
    address public admin;

    // ok: vygl.solidity.access-arithmetic.state-var-default-visibility
    address private owner2;
}
