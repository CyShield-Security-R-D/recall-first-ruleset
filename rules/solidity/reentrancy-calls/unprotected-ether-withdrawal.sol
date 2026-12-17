// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

/// Ticket booth for a small community concert. Fans buy seats with ETH; the
/// organizer collects the proceeds after the show.
contract ConcertTicketBooth {
    address public organizer;
    uint256 public seatPrice;
    bool public saleOpen = true;
    mapping(address => uint256) public seatsOf;
    mapping(address => uint256) public refundable;

    error NotOrganizer();

    modifier onlyOrganizer() {
        require(msg.sender == organizer, "organizer only");
        _;
    }

    constructor(uint256 price) {
        organizer = msg.sender;
        seatPrice = price;
    }

    function buySeats(uint256 count) external payable {
        require(saleOpen, "sold out");
        require(msg.value == count * seatPrice, "wrong amount");
        seatsOf[msg.sender] += count;
    }

    // Anyone can call this and walk away with every ticket sale.
    function collectProceeds() external {
        // ruleid: vygl.solidity.reentrancy-calls.unprotected-ether-withdrawal
        payable(msg.sender).transfer(address(this).balance);
    }

    // Closing the sale is meant for the organizer, but nothing checks it.
    function closeSale() public {
        saleOpen = false;
        // ruleid: vygl.solidity.reentrancy-calls.unprotected-ether-withdrawal
        (bool ok, ) = payable(msg.sender).call{value: address(this).balance}("");
        require(ok, "payout failed");
    }

    // Guarded by the organizer modifier.
    function collectAsOrganizer() external onlyOrganizer {
        // ok: vygl.solidity.reentrancy-calls.unprotected-ether-withdrawal
        payable(msg.sender).transfer(address(this).balance);
    }

    // Guarded by an inline require.
    function settle() public {
        require(msg.sender == organizer, "organizer only");
        saleOpen = false;
        // ok: vygl.solidity.reentrancy-calls.unprotected-ether-withdrawal
        (bool ok, ) = payable(msg.sender).call{value: address(this).balance}("");
        require(ok, "payout failed");
    }

    // Per-fan accounting: each caller only gets their own refund.
    function claimRefund() external {
        uint256 owed = refundable[msg.sender];
        refundable[msg.sender] = 0;
        // ok: vygl.solidity.reentrancy-calls.unprotected-ether-withdrawal
        payable(msg.sender).transfer(owed);
    }

    // Not externally reachable on its own.
    function _drainTo(address payable vault) internal {
        // ok: vygl.solidity.reentrancy-calls.unprotected-ether-withdrawal
        vault.transfer(address(this).balance);
    }

    // Organizer check written with a custom error.
    function emergencyCollect() external {
        if (msg.sender != organizer) revert NotOrganizer();
        // todook: vygl.solidity.reentrancy-calls.unprotected-ether-withdrawal
        payable(msg.sender).transfer(address(this).balance);
    }

    // The caller names the destination and nothing restricts who may call.
    function forwardProceeds(address payable destination) external {
        // todoruleid: vygl.solidity.reentrancy-calls.unprotected-ether-withdrawal
        destination.transfer(address(this).balance);
    }
}
