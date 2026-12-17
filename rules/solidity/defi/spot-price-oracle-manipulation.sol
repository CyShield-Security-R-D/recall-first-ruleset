pragma solidity ^0.8.19;

contract LendingDesk {
    IPair public pool;
    IERC20 public stable;
    IRouter public router;
    IFeed public feed;
    uint256 public lastPrice;

    function pokeFromReserves() external {
        (uint112 reserveStable, uint112 reserveAsset, ) = pool.getReserves();
        // ruleid: vygl.solidity.defi.spot-price-oracle-manipulation
        lastPrice = uint256(reserveStable) * 1e18 / uint256(reserveAsset);
    }

    function lpTokenValue() external view returns (uint256) {
        // ruleid: vygl.solidity.defi.spot-price-oracle-manipulation
        return stable.balanceOf(address(pool)) * 2e18 / pool.totalSupply();
    }

    function pokeFromQuote(uint256 r0, uint256 r1) external {
        uint256 assetPrice;
        // ruleid: vygl.solidity.defi.spot-price-oracle-manipulation
        assetPrice = router.getAmountOut(1e18, r0, r1);
        lastPrice = assetPrice;
    }

    function pokeFromFeed() external {
        (, int256 answer, , uint256 updatedAt, ) = feed.latestRoundData();
        require(answer > 0 && block.timestamp - updatedAt < 30 minutes, "feed unusable");
        // ok: vygl.solidity.defi.spot-price-oracle-manipulation
        lastPrice = uint256(answer) * 1e10;
    }

    function pokeFromTwap(uint256 cumulativeNow, uint256 cumulativeThen, uint256 elapsed) external {
        // ok: vygl.solidity.defi.spot-price-oracle-manipulation
        lastPrice = (cumulativeNow - cumulativeThen) / elapsed;
    }

    function poolDepth() external view returns (uint256) {
        (uint112 stableSide, , ) = pool.getReserves();
        // ok: vygl.solidity.defi.spot-price-oracle-manipulation
        return uint256(stableSide) * 2;
    }
}
