// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

abstract contract OneAtATime {
    uint256 private gate = 1;

    modifier nonReentrant() {
        require(gate == 1, "re-entered");
        gate = 2;
        _;
        gate = 1;
    }
}

/// Bug-bounty board: posters escrow ETH rewards, a curator approves hunters,
/// hunters pull the reward once their report is accepted.
contract BountyBoard is OneAtATime {
    struct Bounty {
        address poster;
        address hunter;
        uint256 reward;
        bool accepted;
    }

    address public curator;
    uint256 public nextId;
    uint256 private unlocked = 1;
    mapping(uint256 => Bounty) public bounties;
    mapping(address => uint256) public stakeOf;

    modifier onlyCurator() {
        require(msg.sender == curator, "curator only");
        _;
    }

    // Uniswap-v2-style mutex under a different name.
    modifier lock() {
        require(unlocked == 1, "locked");
        unlocked = 0;
        _;
        unlocked = 1;
    }

    constructor() {
        curator = msg.sender;
    }

    function postBounty() external payable returns (uint256 id) {
        id = nextId++;
        bounties[id] = Bounty(msg.sender, address(0), msg.value, false);
    }

    function stake() external payable {
        stakeOf[msg.sender] += msg.value;
    }

    function claimReward(uint256 id) external {
        Bounty storage b = bounties[id];
        require(b.accepted && b.hunter == msg.sender, "not claimable");
        // ruleid: vygl.solidity.reentrancy-calls.value-call-without-reentrancy-guard
        (bool ok, ) = payable(b.hunter).call{value: b.reward}("");
        require(ok, "reward transfer failed");
        b.reward = 0;
    }

    function unstake(uint256 amount) public {
        require(stakeOf[msg.sender] >= amount, "insufficient stake");
        // ruleid: vygl.solidity.reentrancy-calls.value-call-without-reentrancy-guard
        (bool ok, ) = msg.sender.call{value: amount, gas: 60000}("");
        require(ok, "unstake failed");
        stakeOf[msg.sender] -= amount;
    }

    function unstakeAll() external {
        uint256 amount = stakeOf[msg.sender];
        // ruleid: vygl.solidity.reentrancy-calls.value-call-without-reentrancy-guard
        payable(msg.sender).transfer(amount);
        stakeOf[msg.sender] = 0;
    }

    function claimRewardGuarded(uint256 id) external nonReentrant {
        Bounty storage b = bounties[id];
        require(b.accepted && b.hunter == msg.sender, "not claimable");
        // ok: vygl.solidity.reentrancy-calls.value-call-without-reentrancy-guard
        (bool ok, ) = payable(b.hunter).call{value: b.reward}("");
        require(ok, "reward transfer failed");
        b.reward = 0;
    }

    function accept(uint256 id, address hunter) external onlyCurator {
        bounties[id].hunter = hunter;
        bounties[id].accepted = true;
    }

    // Curator-only fee sweep.
    function sweepFees(address payable treasury, uint256 amount) external onlyCurator {
        // ok: vygl.solidity.reentrancy-calls.value-call-without-reentrancy-guard
        (bool ok, ) = treasury.call{value: amount}("");
        require(ok, "sweep failed");
    }

    // Curator check written inline.
    function returnStake(address payable staker) external {
        require(msg.sender == curator, "curator only");
        uint256 amount = stakeOf[staker];
        stakeOf[staker] = 0;
        // ok: vygl.solidity.reentrancy-calls.value-call-without-reentrancy-guard
        bool sent = staker.send(amount);
        require(sent, "return failed");
    }

    // Internal helper; reachability is decided by its callers.
    function _pay(address to, uint256 amount) internal {
        // ok: vygl.solidity.reentrancy-calls.value-call-without-reentrancy-guard
        (bool ok, ) = payable(to).call{value: amount}("");
        require(ok, "payment failed");
    }

    // Guarded by a mutex modifier that is simply not called nonReentrant.
    function claimRewardLocked(uint256 id) external lock {
        Bounty storage b = bounties[id];
        require(b.accepted && b.hunter == msg.sender, "not claimable");
        // todook: vygl.solidity.reentrancy-calls.value-call-without-reentrancy-guard
        (bool ok, ) = payable(b.hunter).call{value: b.reward}("");
        require(ok, "reward transfer failed");
        b.reward = 0;
    }

    // The poster is an ordinary user, not an admin, so this equality check is
    // not an access-control gate; the late write is re-enterable.
    function withdrawUnclaimed(uint256 id) external {
        Bounty storage b = bounties[id];
        require(msg.sender == b.poster, "poster only");
        require(!b.accepted, "already accepted");
        // todoruleid: vygl.solidity.reentrancy-calls.value-call-without-reentrancy-guard
        (bool ok, ) = payable(b.poster).call{value: b.reward}("");
        require(ok, "withdraw failed");
        b.reward = 0;
    }
}
