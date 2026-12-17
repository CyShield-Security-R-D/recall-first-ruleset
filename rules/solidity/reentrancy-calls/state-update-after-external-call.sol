// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

abstract contract EntryLatch {
    uint256 private latch = 1;

    modifier nonReentrant() {
        require(latch == 1, "re-entered");
        latch = 2;
        _;
        latch = 1;
    }
}

/// Community garden crowdfund: backers pledge ETH towards seasonal plots and can
/// pull a refund if the season is cancelled.
contract GardenCrowdfund is EntryLatch {
    struct Plot {
        address steward;
        uint256 raised;
        bool funded;
    }

    address public organiser;
    bool public cancelled;
    uint256 public totalRefunded;
    mapping(address => uint256) public pledgeOf;
    mapping(address => uint256) public bonusOwed;
    mapping(uint256 => Plot) public plots;
    mapping(uint256 => uint256) public fundedAt;
    mapping(uint256 => mapping(address => uint256)) public plotShare;

    constructor() {
        organiser = msg.sender;
    }

    function pledge(uint256 plotId) external payable {
        pledgeOf[msg.sender] += msg.value;
        plotShare[plotId][msg.sender] += msg.value;
        plots[plotId].raised += msg.value;
    }

    function cancelSeason() external {
        require(msg.sender == organiser, "organiser only");
        cancelled = true;
    }

    function refund() external {
        require(cancelled, "season still on");
        uint256 amount = pledgeOf[msg.sender];
        require(amount > 0, "no pledge");
        // ruleid: vygl.solidity.reentrancy-calls.state-update-after-external-call
        (bool sent, ) = payable(msg.sender).call{value: amount}("");
        require(sent, "refund failed");
        pledgeOf[msg.sender] = 0;
    }

    function withdrawPlotShare(uint256 plotId) external {
        require(cancelled, "season still on");
        uint256 share = plotShare[plotId][msg.sender];
        bool ok;
        bytes memory reason;
        // ruleid: vygl.solidity.reentrancy-calls.state-update-after-external-call
        (ok, reason) = msg.sender.call{value: share}("");
        require(ok, string(reason));
        plotShare[plotId][msg.sender] = 0;
    }

    function claimBonus() external {
        uint256 bonus = bonusOwed[msg.sender];
        // ruleid: vygl.solidity.reentrancy-calls.state-update-after-external-call
        payable(msg.sender).call{value: bonus}("");
        bonusOwed[msg.sender] -= bonus;
    }

    function markFunded(uint256 plotId) external {
        require(msg.sender == organiser, "organiser only");
        // ruleid: vygl.solidity.reentrancy-calls.state-update-after-external-call
        (bool ok, ) = plots[plotId].steward.call(abi.encodeWithSignature("onPlotFunded(uint256)", plotId));
        require(ok, "steward hook failed");
        fundedAt[plotId] = block.timestamp;
    }

    // Checks-effects-interactions: the pledge is cleared before ETH leaves.
    function refundInOrder() external {
        require(cancelled, "season still on");
        uint256 amount = pledgeOf[msg.sender];
        pledgeOf[msg.sender] = 0;
        // ok: vygl.solidity.reentrancy-calls.state-update-after-external-call
        (bool sent, ) = payable(msg.sender).call{value: amount}("");
        require(sent, "refund failed");
    }

    // Late write, but the latch blocks re-entry.
    function refundLatched() external nonReentrant {
        require(cancelled, "season still on");
        uint256 amount = pledgeOf[msg.sender];
        // ok: vygl.solidity.reentrancy-calls.state-update-after-external-call
        (bool sent, ) = payable(msg.sender).call{value: amount}("");
        require(sent, "refund failed");
        pledgeOf[msg.sender] = 0;
    }

    // Only a local tally is touched after the call.
    function sweepDust(address payable[] calldata backers) external {
        require(msg.sender == organiser, "organiser only");
        uint256 paid = 0;
        for (uint256 i = 0; i < backers.length; i++) {
            uint256 dust = pledgeOf[backers[i]] % 1 gwei;
            pledgeOf[backers[i]] -= dust;
            // ok: vygl.solidity.reentrancy-calls.state-update-after-external-call
            (bool ok, ) = backers[i].call{value: dust}("");
            require(ok, "dust transfer failed");
            paid += dust;
        }
        totalRefunded += paid;
    }

    // The steward is paid before the plot record (a struct field) is reset.
    function releasePlot(uint256 plotId) external {
        Plot storage plot = plots[plotId];
        require(msg.sender == plot.steward, "steward only");
        // todoruleid: vygl.solidity.reentrancy-calls.state-update-after-external-call
        (bool ok, ) = payable(plot.steward).call{value: plot.raised}("");
        require(ok, "release failed");
        plots[plotId].raised = 0;
    }

    // The pledge entry is deleted only after ETH has left.
    function refundAndForget() external {
        require(cancelled, "season still on");
        // todoruleid: vygl.solidity.reentrancy-calls.state-update-after-external-call
        (bool sent, ) = payable(msg.sender).call{value: pledgeOf[msg.sender]}("");
        require(sent, "refund failed");
        delete pledgeOf[msg.sender];
    }
}
