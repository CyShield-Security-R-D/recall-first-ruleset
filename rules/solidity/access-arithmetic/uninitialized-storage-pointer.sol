pragma solidity ^0.4.24;

contract Registry {
    struct Record {
        address owner;
        uint256 value;
    }

    Record[] public records;
    address public admin;

    function update(uint256 idx, uint256 v) public {
        // ruleid: vygl.solidity.access-arithmetic.uninitialized-storage-pointer
        Record storage r;
        r.value = v;
        records[idx] = r;
    }

    function updateSafe(uint256 idx, uint256 v) public {
        // ok: vygl.solidity.access-arithmetic.uninitialized-storage-pointer
        Record storage r = records[idx];
        r.value = v;
    }

    function readCopy(uint256 idx) public view returns (uint256) {
        // ok: vygl.solidity.access-arithmetic.uninitialized-storage-pointer
        Record memory r = records[idx];
        return r.value;
    }
}
