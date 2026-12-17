// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract Airdrop {
    address payable[] public recipients;
    mapping(address => uint256) public claimable;

    // Vulnerable: one reverting recipient blocks the entire payout loop.
    function distribute(uint256 amount) external {
        for (uint256 i = 0; i < recipients.length; i++) {
            // ruleid: vygl.solidity.reentrancy-calls.external-call-in-loop
            recipients[i].transfer(amount);
        }
    }

    // Vulnerable: low-level value call inside a while loop.
    function payAll(uint256 amount) external {
        uint256 i = 0;
        while (i < recipients.length) {
            // ruleid: vygl.solidity.reentrancy-calls.external-call-in-loop
            (bool ok, ) = recipients[i].call{value: amount}("");
            require(ok, "pay failed");
            i++;
        }
    }

    // Safe: pull pattern — each recipient withdraws their own funds, no loop.
    function claim() external {
        uint256 amount = claimable[msg.sender];
        claimable[msg.sender] = 0;
        // ok: vygl.solidity.reentrancy-calls.external-call-in-loop
        payable(msg.sender).transfer(amount);
    }
}
