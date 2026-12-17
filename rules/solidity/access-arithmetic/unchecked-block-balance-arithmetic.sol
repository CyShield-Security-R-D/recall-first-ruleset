// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract Ledger {
    mapping(address => uint256) public balances;
    uint256[] public buckets;
    uint256 public total;

    function withdraw(uint256 amount) public {
        require(balances[msg.sender] >= amount, "insufficient");
        unchecked {
            // ruleid: vygl.solidity.access-arithmetic.unchecked-block-balance-arithmetic
            balances[msg.sender] -= amount;
        }
    }

    function credit(address to, uint256 amount) public {
        unchecked {
            // ruleid: vygl.solidity.access-arithmetic.unchecked-block-balance-arithmetic
            balances[to] += amount;
        }
    }

    function rewrite(address to, uint256 amount) public {
        unchecked {
            // ruleid: vygl.solidity.access-arithmetic.unchecked-block-balance-arithmetic
            balances[to] = balances[to] + amount;
        }
    }

    function bucketAdd(uint256 i, uint256 v) public {
        unchecked {
            // ruleid: vygl.solidity.access-arithmetic.unchecked-block-balance-arithmetic
            buckets[i] += v;
        }
    }

    // Safe: bare-scalar loop-counter increment inside unchecked is the standard,
    // provably-bounded idiom — must NOT match.
    function sum(uint256[] calldata xs) public pure returns (uint256 s) {
        for (uint256 i = 0; i < xs.length; ) {
            s += xs[i];
            // ok: vygl.solidity.access-arithmetic.unchecked-block-balance-arithmetic
            unchecked { ++i; }
        }
    }

    // Safe: scalar accumulator increment inside unchecked (not a mapping/array LHS).
    function bumpScalar(uint256 amount) public {
        unchecked {
            // ok: vygl.solidity.access-arithmetic.unchecked-block-balance-arithmetic
            total += amount;
        }
    }

    // Safe: mapping arithmetic OUTSIDE an unchecked block is compiler-checked.
    function safeCredit(address to, uint256 amount) public {
        // ok: vygl.solidity.access-arithmetic.unchecked-block-balance-arithmetic
        balances[to] += amount;
    }
}
