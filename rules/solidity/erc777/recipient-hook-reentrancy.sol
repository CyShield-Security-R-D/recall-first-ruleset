pragma solidity ^0.8.19;

contract PointsToken is ReentrancyGuard {
    IERC1820Registry constant REGISTRY = IERC1820Registry(0x1820a4B7618BdE71Dce8cdc73aAB6C95905faD24);
    bytes32 constant RECIPIENT_HASH = keccak256("ERC777TokensRecipient");
    mapping(address => uint256) private ledger;
    uint256 private supply;

    function award(address to, uint256 points) external {
        address hook = REGISTRY.getInterfaceImplementer(to, RECIPIENT_HASH);
        if (hook != address(0)) {
            // ruleid: vygl.solidity.erc777.recipient-hook-reentrancy
            IERC777Recipient(hook).tokensReceived(msg.sender, address(0), to, points, "", "");
        }
        ledger[to] += points;
        supply += points;
    }

    function _notify(address from, address to, uint256 points) private {
        address hook = REGISTRY.getInterfaceImplementer(to, RECIPIENT_HASH);
        // ruleid: vygl.solidity.erc777.recipient-hook-reentrancy
        IPointsHook(hook).tokensReceived(msg.sender, from, to, points, "", "");
    }

    function gift(address to, uint256 points) external nonReentrant {
        ledger[msg.sender] -= points;
        ledger[to] += points;
        address hook = REGISTRY.getInterfaceImplementer(to, RECIPIENT_HASH);
        if (hook != address(0)) {
            // ok: vygl.solidity.erc777.recipient-hook-reentrancy
            IERC777Recipient(hook).tokensReceived(msg.sender, msg.sender, to, points, "", "");
        }
    }

    function plainGift(address to, uint256 points) external {
        ledger[msg.sender] -= points;
        // ok: vygl.solidity.erc777.recipient-hook-reentrancy
        ledger[to] += points;
    }
}
