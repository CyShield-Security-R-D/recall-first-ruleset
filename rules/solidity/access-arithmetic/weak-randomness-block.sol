pragma solidity ^0.8.0;

interface IVRF {
    function requestRandomWords() external returns (uint256);
}

contract Lottery {
    IVRF private vrf;
    uint256 private nonce;
    uint256 private seed;

    function pickWinner(uint256 numPlayers) public view returns (uint256) {
        // ruleid: vygl.solidity.access-arithmetic.weak-randomness-block
        return uint(keccak256(abi.encodePacked(block.timestamp, msg.sender))) % numPlayers;
    }

    function rollDice() public view returns (uint256) {
        // ruleid: vygl.solidity.access-arithmetic.weak-randomness-block
        return block.difficulty % 6;
    }

    function badSeed() public view returns (uint256) {
        // ruleid: vygl.solidity.access-arithmetic.weak-randomness-block
        return uint(blockhash(block.number - 1)) % 100;
    }

    function prevrandaoSeed() public view returns (uint256) {
        // ruleid: vygl.solidity.access-arithmetic.weak-randomness-block
        return uint256(keccak256(abi.encode(block.prevrandao, nonce)));
    }

    function bareKeccakNow() public view returns (bytes32) {
        // ruleid: vygl.solidity.access-arithmetic.weak-randomness-block
        return keccak256(abi.encodePacked(now));
    }

    function coinbaseHash() public view returns (bytes32) {
        // ruleid: vygl.solidity.access-arithmetic.weak-randomness-block
        return keccak256(abi.encodePacked(block.coinbase, block.timestamp));
    }

    function timestampMod() public view returns (uint256) {
        // ruleid: vygl.solidity.access-arithmetic.weak-randomness-block
        return block.timestamp % 256;
    }

    function numberMod() public view returns (uint256) {
        // ruleid: vygl.solidity.access-arithmetic.weak-randomness-block
        return block.number % 10;
    }

    function blockhashMod() public view returns (uint256) {
        // ruleid: vygl.solidity.access-arithmetic.weak-randomness-block
        return uint256(blockhash(block.number - 1)) % 7;
    }

    function gasleftSeed() public view returns (bytes32) {
        // ruleid: vygl.solidity.access-arithmetic.weak-randomness-block
        return keccak256(abi.encodePacked(gasleft(), msg.sender));
    }

    uint256 public lastUpdated;
    uint256 public deadline;

    function assignBlockhash() public {
        // ruleid: vygl.solidity.access-arithmetic.weak-randomness-block
        seed = uint(blockhash(block.number - 1));
    }

    // Ordinary timekeeping — assigning a block attribute to a state var is NOT
    // randomness and must NOT match.
    function touch() public {
        // ok: vygl.solidity.access-arithmetic.weak-randomness-block
        lastUpdated = block.timestamp;
    }

    function setDeadline() public {
        // ok: vygl.solidity.access-arithmetic.weak-randomness-block
        deadline = block.timestamp + 7 days;
    }

    function recordBlock() public {
        // ok: vygl.solidity.access-arithmetic.weak-randomness-block
        lastUpdated = block.number;
    }

    function safeRandom() public returns (uint256) {
        // ok: vygl.solidity.access-arithmetic.weak-randomness-block
        return vrf.requestRandomWords();
    }

    function hashUserInput(bytes32 a, bytes32 b) public pure returns (bytes32) {
        // ok: vygl.solidity.access-arithmetic.weak-randomness-block
        return keccak256(abi.encodePacked(a, b));
    }

    function plainModulo(uint256 x) public pure returns (uint256) {
        // ok: vygl.solidity.access-arithmetic.weak-randomness-block
        return x % 10;
    }
}
