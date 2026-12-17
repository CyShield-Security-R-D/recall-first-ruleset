pragma solidity ^0.8.19;

contract BatchExecutor {
    function runAll(bytes[] calldata steps) external payable returns (bytes[] memory outputs) {
        outputs = new bytes[](steps.length);
        for (uint256 n = 0; n < steps.length; n++) {
            // ruleid: vygl.solidity.multicall.msg-value-in-multicall-context
            (bool done, bytes memory out) = address(this).delegatecall(steps[n]);
            require(done, "step failed");
            outputs[n] = out;
        }
    }

    function upgradeHook(address impl, bytes calldata init) external {
        // ok: vygl.solidity.multicall.msg-value-in-multicall-context
        (bool done, ) = impl.delegatecall(init);
        require(done, "init failed");
    }
}

contract TicketBooth is Ownable, Multicall {
    mapping(address => uint256) public credit;
    uint256 public constant FEE = 0.05 ether;

    function topUp() external payable {
        // ruleid: vygl.solidity.multicall.msg-value-in-multicall-context
        credit[msg.sender] += msg.value;
    }

    function buy(uint256 seats) external payable {
        // ruleid: vygl.solidity.multicall.msg-value-in-multicall-context
        require(msg.value >= seats * FEE, "underpaid");
    }

    function spend(uint256 amount) external payable {
        // ok: vygl.solidity.multicall.msg-value-in-multicall-context
        require(msg.value == 0, "no ether here");
        credit[msg.sender] -= amount;
    }
}

contract DonationJar is Ownable {
    uint256 public raised;

    function donate() external payable {
        // ok: vygl.solidity.multicall.msg-value-in-multicall-context
        raised += msg.value;
    }
}
