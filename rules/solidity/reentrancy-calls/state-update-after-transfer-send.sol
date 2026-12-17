// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

interface IBadgeToken {
    function transfer(address to, uint256 amount) external returns (bool);
}

abstract contract SingleEntry {
    bool private busy;

    modifier nonReentrant() {
        require(!busy, "busy");
        busy = true;
        _;
        busy = false;
    }
}

/// Tip jar for a community radio station: listeners tip shows, hosts cash out.
contract RadioTipJar is SingleEntry {
    IBadgeToken public immutable badge;
    mapping(address => uint256) public tipsFor;
    mapping(uint256 => address) public showHost;
    mapping(address => uint256) public lastCashOut;
    mapping(address => bool) public badgeClaimed;

    constructor(IBadgeToken badgeToken) {
        badge = badgeToken;
    }

    function tip(uint256 showId) external payable {
        address host = showHost[showId];
        require(host != address(0), "unknown show");
        tipsFor[host] += msg.value;
    }

    function cashOut() external {
        uint256 amount = tipsFor[msg.sender];
        require(amount > 0, "nothing to cash out");
        // ruleid: vygl.solidity.reentrancy-calls.state-update-after-transfer-send
        payable(msg.sender).transfer(amount);
        tipsFor[msg.sender] = 0;
    }

    function cashOutTo(address payable wallet) external {
        uint256 amount = tipsFor[msg.sender];
        // ruleid: vygl.solidity.reentrancy-calls.state-update-after-transfer-send
        bool delivered = wallet.send(amount);
        if (delivered) {
            tipsFor[msg.sender] -= amount;
        }
    }

    function endShow(uint256 showId) external {
        address host = showHost[showId];
        require(msg.sender == host, "host only");
        // ruleid: vygl.solidity.reentrancy-calls.state-update-after-transfer-send
        payable(host).transfer(tipsFor[host]);
        delete showHost[showId];
        tipsFor[host] = 0;
    }

    function stampedCashOut() external {
        uint256 amount = tipsFor[msg.sender];
        tipsFor[msg.sender] = 0;
        // ruleid: vygl.solidity.reentrancy-calls.state-update-after-transfer-send
        payable(msg.sender).transfer(amount);
        lastCashOut[msg.sender] = block.timestamp;
    }

    // Balance zeroed first, then paid out.
    function cashOutInOrder() external {
        uint256 amount = tipsFor[msg.sender];
        tipsFor[msg.sender] = 0;
        lastCashOut[msg.sender] = block.timestamp;
        // ok: vygl.solidity.reentrancy-calls.state-update-after-transfer-send
        payable(msg.sender).transfer(amount);
    }

    // Late write, but the function is guarded.
    function cashOutGuarded() external nonReentrant {
        uint256 amount = tipsFor[msg.sender];
        // ok: vygl.solidity.reentrancy-calls.state-update-after-transfer-send
        payable(msg.sender).transfer(amount);
        tipsFor[msg.sender] = 0;
    }

    // A two-argument token transfer is not an ETH transfer/send.
    function claimBadge() external {
        require(!badgeClaimed[msg.sender], "already claimed");
        // ok: vygl.solidity.reentrancy-calls.state-update-after-transfer-send
        badge.transfer(msg.sender, 1);
        badgeClaimed[msg.sender] = true;
    }

    // Hosts paid in one go; only a memory receipt array is written afterwards.
    function payHosts(uint256[] calldata showIds) external returns (uint256[] memory receipts) {
        receipts = new uint256[](showIds.length);
        for (uint256 i = 0; i < showIds.length; i++) {
            address host = showHost[showIds[i]];
            uint256 amount = tipsFor[host];
            tipsFor[host] = 0;
            // todook: vygl.solidity.reentrancy-calls.state-update-after-transfer-send
            payable(host).transfer(amount);
            receipts[i] = amount;
        }
    }

    // send() wrapped in require(...): same late write as in cashOutTo().
    function cashOutStrict(address payable wallet) external {
        uint256 amount = tipsFor[msg.sender];
        // ruleid: vygl.solidity.reentrancy-calls.state-update-after-transfer-send
        require(wallet.send(amount), "send failed");
        tipsFor[msg.sender] = 0;
    }
}
