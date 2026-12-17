pragma solidity ^0.8.0;

contract Auction {
    uint256 public endTime;
    uint256 public sequenceCounter;
    mapping(address => uint256) public balances;

    function bid() public payable {
        // ruleid: vygl.solidity.access-arithmetic.block-timestamp-dependence
        require(block.timestamp <= endTime, "auction ended");
        balances[msg.sender] += msg.value;
    }

    function release() public {
        // ruleid: vygl.solidity.access-arithmetic.block-timestamp-dependence
        if (block.timestamp >= endTime) {
            payable(msg.sender).transfer(balances[msg.sender]);
        }
    }

    // a plain counter increment is not timestamp dependence
    function nextSequence() public returns (uint256) {
        // ok: vygl.solidity.access-arithmetic.block-timestamp-dependence
        sequenceCounter = sequenceCounter + 1;
        return sequenceCounter;
    }
}
