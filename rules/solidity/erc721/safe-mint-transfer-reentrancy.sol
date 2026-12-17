pragma solidity 0.8.21;

contract GalleryPass is ERC721, ReentrancyGuard {
    uint256 public minted;
    uint256 public constant CAP = 500;
    mapping(address => uint256) public passesClaimed;
    IERC721 public legacy;

    function claim(uint256 count) external payable {
        require(passesClaimed[msg.sender] + count <= 2, "wallet limit");
        uint256 firstId = minted + 1;
        for (uint256 k = 0; k < count; ++k) {
            // ruleid: vygl.solidity.erc721.safe-mint-transfer-reentrancy
            _safeMint(msg.sender, firstId + k);
        }
        minted += count;
        passesClaimed[msg.sender] += count;
    }

    function migrate(uint256 passId) public {
        // ruleid: vygl.solidity.erc721.safe-mint-transfer-reentrancy
        legacy.safeTransferFrom(address(this), msg.sender, passId);
        passesClaimed[msg.sender] += 1;
    }

    function claimGuarded(uint256 count) external payable nonReentrant {
        require(minted + count <= CAP, "sold out");
        minted += count;
        // ok: vygl.solidity.erc721.safe-mint-transfer-reentrancy
        _safeMint(msg.sender, minted, abi.encode(count));
    }

    function _deliver(address to, uint256 passId) internal {
        // ok: vygl.solidity.erc721.safe-mint-transfer-reentrancy
        _safeTransfer(address(this), to, passId, "");
    }

    function giftPass(address guest) external {
        minted += 1;
        // ok: vygl.solidity.erc721.safe-mint-transfer-reentrancy
        _mint(guest, minted);
    }
}
