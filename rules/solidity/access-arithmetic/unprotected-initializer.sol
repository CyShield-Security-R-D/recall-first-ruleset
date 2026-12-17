pragma solidity ^0.8.0;

contract UpgradeableVault {
    address public owner;
    bool private initialized;

    modifier initializer() {
        require(!initialized, "already initialized");
        initialized = true;
        _;
    }

    // ruleid: vygl.solidity.access-arithmetic.unprotected-initializer
    function initialize(address _owner) public {
        owner = _owner;
    }

    // ruleid: vygl.solidity.access-arithmetic.unprotected-initializer
    function init(address _owner) external {
        owner = _owner;
    }

    // ruleid: vygl.solidity.access-arithmetic.unprotected-initializer
    function setup(address _owner) external {
        owner = _owner;
    }

    // ok: vygl.solidity.access-arithmetic.unprotected-initializer
    function initialize2(address _owner) public initializer {
        owner = _owner;
    }

    // ok: vygl.solidity.access-arithmetic.unprotected-initializer
    function initGuarded(address _owner) external {
        require(!initialized, "already initialized");
        initialized = true;
        owner = _owner;
    }

    // ok: vygl.solidity.access-arithmetic.unprotected-initializer
    function __init(address _owner) internal {
        owner = _owner;
    }
}

contract GuardedInit {
    address public owner;

    modifier initializer() {
        _;
    }

    // ok: vygl.solidity.access-arithmetic.unprotected-initializer
    function initialize(address _owner) public initializer {
        owner = _owner;
    }

    // ok: vygl.solidity.access-arithmetic.unprotected-initializer
    function setup(address _owner) external virtual initializer {
        owner = _owner;
    }
}
