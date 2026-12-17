pragma solidity ^0.8.0;

contract Payments {
    mapping(address => uint256) public credited;

    function payout(address payable to, uint256 amount) public {
        // ruleid: vygl.solidity.access-arithmetic.unchecked-call-return
        to.call{value: amount}("");
        credited[to] += amount;
    }

    function notify(address to, bytes memory data) public {
        // ruleid: vygl.solidity.access-arithmetic.unchecked-call-return
        to.call(data);
    }

    function legacySend(address payable to, uint256 amount) public {
        // ruleid: vygl.solidity.access-arithmetic.unchecked-call-return
        to.send(amount);
    }

    function rawDelegate(address to, bytes memory data) public {
        // ruleid: vygl.solidity.access-arithmetic.unchecked-call-return
        to.delegatecall(data);
    }

    function rawStatic(address to, bytes memory data) public view {
        // ruleid: vygl.solidity.access-arithmetic.unchecked-call-return
        to.staticcall(data);
    }

    function gasOpt(address to, bytes memory data) public {
        // ruleid: vygl.solidity.access-arithmetic.unchecked-call-return
        to.call{gas: 5000}(data);
    }

    function safePayout(address payable to, uint256 amount) public {
        // ok: vygl.solidity.access-arithmetic.unchecked-call-return
        (bool success, ) = to.call{value: amount}("");
        require(success, "transfer failed");
    }

    function safeDelegate(address to, bytes memory data) public returns (bool) {
        // ok: vygl.solidity.access-arithmetic.unchecked-call-return
        (bool ok, ) = to.delegatecall(data);
        return ok;
    }
}
