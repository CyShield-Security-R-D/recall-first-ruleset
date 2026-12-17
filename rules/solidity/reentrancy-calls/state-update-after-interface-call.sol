// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

interface IERC20 {
    function transfer(address to, uint256 amount) external returns (bool);
    function transferFrom(address from, address to, uint256 amount) external returns (bool);
}

contract Staking {
    mapping(address => uint256) public staked;

    // Vulnerable: external token transfer precedes the accounting update,
    // so an ERC777-style callback can re-enter unstake().
    function unstake(IERC20 token, uint256 amount) external {
        // ruleid: vygl.solidity.reentrancy-calls.state-update-after-interface-call
        token.transfer(msg.sender, amount);
        staked[msg.sender] = 0;
    }

    // Vulnerable: transferFrom before incrementing the staked balance.
    function stake(IERC20 token, uint256 amount) external {
        // ruleid: vygl.solidity.reentrancy-calls.state-update-after-interface-call
        token.transferFrom(msg.sender, address(this), amount);
        staked[msg.sender] += amount;
    }

    uint256 public totalStaked;

    // Vulnerable: decrement after transfer.
    function unstakeDec(IERC20 token, uint256 amount) external {
        // ruleid: vygl.solidity.reentrancy-calls.state-update-after-interface-call
        token.transfer(msg.sender, amount);
        staked[msg.sender] -= amount;
    }

    // Not reported: a bare scalar state write after transfer is intentionally
    // out of scope (avoids matching function-local scalars).
    function drain(IERC20 token, uint256 amount) external {
        // ok: vygl.solidity.reentrancy-calls.state-update-after-interface-call
        token.transfer(msg.sender, amount);
        totalStaked = 0;
    }

    // Safe: nonReentrant mutex prevents cross-contract re-entry.
    function unstakeGuarded(IERC20 token, uint256 amount) external nonReentrant {
        // ok: vygl.solidity.reentrancy-calls.state-update-after-interface-call
        token.transfer(msg.sender, amount);
        staked[msg.sender] -= amount;
    }

    modifier nonReentrant() {
        _;
    }

    // Vulnerable: SafeERC20 safeTransfer before accounting.
    function unstakeSafeLib(IERC20 token, uint256 amount) external {
        // ruleid: vygl.solidity.reentrancy-calls.state-update-after-interface-call
        token.safeTransfer(msg.sender, amount);
        staked[msg.sender] -= amount;
    }

    // Vulnerable: delete after transfer.
    function exit(IERC20 token, uint256 amount) external {
        // ruleid: vygl.solidity.reentrancy-calls.state-update-after-interface-call
        token.transfer(msg.sender, amount);
        delete staked[msg.sender];
    }

    // Safe: effects applied before the external interaction.
    function unstakeSafe(IERC20 token, uint256 amount) external {
        // ok: vygl.solidity.reentrancy-calls.state-update-after-interface-call
        staked[msg.sender] = 0;
        token.transfer(msg.sender, amount);
    }
}
