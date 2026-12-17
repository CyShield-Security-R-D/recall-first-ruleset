pragma solidity ^0.8.19;

contract CollateralValuer {
    IKeep3rV2Oracle public keeperFeed;
    IAggregator public usdFeed;
    address public pair;
    uint256 public cachedQuote;

    function collateralValue(uint256 units) external view returns (uint256) {
        // ruleid: vygl.solidity.defi.keeper-network-spot-oracle
        return keeperFeed.current(pair, units, 1e18);
    }

    function refreshQuote(uint256 units) external {
        // ruleid: vygl.solidity.defi.keeper-network-spot-oracle
        cachedQuote = keeperFeed.current(pair, units, 1e18) * 97 / 100;
    }

    function usdValue(uint256 units) external view returns (uint256) {
        // ruleid: vygl.solidity.defi.keeper-network-spot-oracle
        return units * uint256(usdFeed.latestAnswer()) / 1e8;
    }

    function usdValueChecked(uint256 units) external view returns (uint256) {
        (uint80 roundId, int256 answer, , uint256 updatedAt, uint80 answeredIn) = usdFeed.latestRoundData();
        require(answer > 0 && answeredIn >= roundId, "bad round");
        require(block.timestamp - updatedAt < 1 hours, "stale");
        // ok: vygl.solidity.defi.keeper-network-spot-oracle
        return units * uint256(answer) / 1e8;
    }

    function averagedValue(uint256 units) external view returns (uint256) {
        // ok: vygl.solidity.defi.keeper-network-spot-oracle
        return keeperFeed.quote(pair, units, 1e18, 8);
    }
}
