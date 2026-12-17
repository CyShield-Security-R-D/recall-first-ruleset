pragma solidity ^0.8.19;

contract ScratchCard {
    mapping(address => uint256) public committedAt;

    function scratch() external view returns (uint256) {
        // ruleid: vygl.solidity.crypto.blockhash-current-or-future-block
        bytes32 entropy = blockhash(block.number);
        return uint256(entropy) % 100;
    }

    function pickWinner(address[] calldata entrants) external view returns (address) {
        // ruleid: vygl.solidity.crypto.blockhash-current-or-future-block
        uint256 draw = uint256(blockhash(block.number + 3));
        return entrants[draw % entrants.length];
    }

    function legacyDraw() external view returns (bytes32) {
        // ruleid: vygl.solidity.crypto.blockhash-current-or-future-block
        return block.blockhash(block.number);
    }

    function commit() external {
        committedAt[msg.sender] = block.number;
    }

    function reveal() external view returns (uint256) {
        uint256 target = committedAt[msg.sender];
        require(target != 0 && block.number > target, "too early");
        // ok: vygl.solidity.crypto.blockhash-current-or-future-block
        return uint256(blockhash(target)) % 100;
    }

    function previousHash() external view returns (bytes32) {
        // ok: vygl.solidity.crypto.blockhash-current-or-future-block
        return blockhash(block.number - 1);
    }
}
