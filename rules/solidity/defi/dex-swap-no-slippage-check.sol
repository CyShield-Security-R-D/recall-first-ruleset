pragma solidity ^0.8.19;

contract FeeConverter {
    IRouterV2 public v2;
    ISwapRouter public v3;
    address public weth;
    address public reward;

    function dumpFees(uint256 qty, address[] calldata route) external {
        // ruleid: vygl.solidity.defi.dex-swap-no-slippage-check
        v2.swapExactTokensForTokens(qty, 0, route, address(this), block.timestamp);
    }

    function wrapAndBuy(address[] calldata route) external payable {
        // ruleid: vygl.solidity.defi.dex-swap-no-slippage-check
        v2.swapExactETHForTokens{value: msg.value}(0, route, msg.sender, block.timestamp + 60);
    }

    function buyExactReward(uint256 wanted, address[] calldata route) external {
        // ruleid: vygl.solidity.defi.dex-swap-no-slippage-check
        v2.swapTokensForExactTokens(wanted, type(uint256).max, route, msg.sender, block.timestamp);
    }

    function convertOnV3(uint256 qty) external returns (uint256) {
        // ruleid: vygl.solidity.defi.dex-swap-no-slippage-check
        return v3.exactInputSingle(ISwapRouter.ExactInputSingleParams({
            tokenIn: weth, tokenOut: reward, fee: 500, recipient: address(this),
            deadline: block.timestamp, amountIn: qty, amountOutMinimum: 0, sqrtPriceLimitX96: 0
        }));
    }

    function dumpFeesBounded(uint256 qty, uint256 floorOut, address[] calldata route) external {
        // ok: vygl.solidity.defi.dex-swap-no-slippage-check
        v2.swapExactTokensForTokens(qty, floorOut, route, address(this), block.timestamp);
    }

    function buyExactRewardBounded(uint256 wanted, uint256 ceilingIn, address[] calldata route) external {
        // ok: vygl.solidity.defi.dex-swap-no-slippage-check
        v2.swapTokensForExactTokens(wanted, ceilingIn, route, msg.sender, block.timestamp);
    }

    function convertOnV3Bounded(uint256 qty, uint256 quoted) external returns (uint256) {
        uint256 floorOut = (quoted * 995) / 1000;
        // ok: vygl.solidity.defi.dex-swap-no-slippage-check
        return v3.exactInputSingle(ISwapRouter.ExactInputSingleParams({
            tokenIn: weth, tokenOut: reward, fee: 500, recipient: address(this),
            deadline: block.timestamp, amountIn: qty, amountOutMinimum: floorOut, sqrtPriceLimitX96: 0
        }));
    }
}
