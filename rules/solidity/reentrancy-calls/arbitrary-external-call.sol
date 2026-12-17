// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

interface IPullableToken {
    function transferFrom(address from, address to, uint256 amount) external returns (bool);
}

/// One-click deposit helper for a yield vault. Users send ETH or tokens and the
/// helper routes them through a swap venue before the vault deposit happens.
contract VaultZapHelper {
    address public keeper;
    address public immutable feeSink;
    mapping(address => bool) public trustedVenues;
    mapping(address => mapping(address => uint256)) public credited;

    error NotKeeper();

    modifier onlyKeeper() {
        if (msg.sender != keeper) revert NotKeeper();
        _;
    }

    constructor(address sink) {
        keeper = msg.sender;
        feeSink = sink;
    }

    // The caller picks both the venue and the raw swap payload, and the helper
    // spends its own ETH on it.
    function zapWithEth(address venue, bytes calldata swapPayload) external payable {
        // ruleid: vygl.solidity.reentrancy-calls.arbitrary-external-call
        (bool ok, ) = venue.call{value: msg.value}(swapPayload);
        require(ok, "swap leg failed");
    }

    // A generic forwarder that was meant to be internal but shipped public.
    function forward(address hop, bytes memory instruction) public returns (bytes memory) {
        // ruleid: vygl.solidity.reentrancy-calls.arbitrary-external-call
        (bool ok, bytes memory reply) = hop.call(instruction);
        require(ok, "hop failed");
        return reply;
    }

    // Unchecked fire-and-forget variant: same problem, return value ignored.
    function nudge(address anyContract, bytes calldata blob) external {
        // ruleid: vygl.solidity.reentrancy-calls.arbitrary-external-call
        anyContract.call(blob);
    }

    // Keeper-only rescue path for stuck approvals.
    function keeperExec(address target, bytes calldata data) external onlyKeeper {
        // ok: vygl.solidity.reentrancy-calls.arbitrary-external-call
        (bool ok, ) = target.call(data);
        require(ok, "keeper exec failed");
    }

    // Same rescue path, authorised with an inline require.
    function keeperPing(address target, bytes calldata data) external {
        require(msg.sender == keeper, "keeper only");
        // ok: vygl.solidity.reentrancy-calls.arbitrary-external-call
        (bool ok, ) = target.call(data);
        require(ok, "keeper ping failed");
    }

    // Internal plumbing: only reachable through functions that vet the venue.
    function _routeSwap(address venue, bytes memory payload, uint256 value) internal returns (bool ok) {
        // ok: vygl.solidity.reentrancy-calls.arbitrary-external-call
        (ok, ) = venue.call{value: value}(payload);
    }

    // The target is the fixed fee sink, not something the caller chooses.
    function reportFees(uint256 amount) external {
        // ok: vygl.solidity.reentrancy-calls.arbitrary-external-call
        (bool ok, ) = feeSink.call(abi.encodeWithSignature("recordFees(uint256)", amount));
        require(ok, "fee report failed");
    }

    function setVenue(address venue, bool allowed) external onlyKeeper {
        trustedVenues[venue] = allowed;
    }

    function zapViaTrustedVenue(address venue, bytes calldata swapPayload) external payable {
        require(trustedVenues[venue], "venue not allowed");
        require(_routeSwap(venue, swapPayload, msg.value), "swap leg failed");
    }

    // Multi-token deposit: the token is caller-chosen but the calldata is a fixed
    // transferFrom that can only pull the caller's own approved balance.
    function depositToken(address token, uint256 amount) external {
        // todook: vygl.solidity.reentrancy-calls.arbitrary-external-call
        (bool ok, bytes memory ret) = token.call(
            abi.encodeWithSelector(IPullableToken.transferFrom.selector, msg.sender, address(this), amount)
        );
        require(ok && (ret.length == 0 || abi.decode(ret, (bool))), "pull failed");
        credited[token][msg.sender] += amount;
    }

    // Keeper check written with a custom error instead of require(...).
    function keeperBatch(address target, bytes calldata data) external {
        if (msg.sender != keeper) revert NotKeeper();
        // todook: vygl.solidity.reentrancy-calls.arbitrary-external-call
        (bool ok, ) = target.call(data);
        require(ok, "keeper batch failed");
    }
}
