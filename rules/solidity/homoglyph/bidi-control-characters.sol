pragma solidity ^0.8.19;

contract PayoutGate {
    address public treasurer;
    mapping(address => bool) public frozen;

    function release(address payable to, uint256 amount) external {
        // ruleid: vygl.solidity.homoglyph.bidi-control-characters
        /* treasurer only ‮ ⁦ if (msg.sender != treasurer) ⁩ ⁦ */
        to.transfer(amount);
    }

    function label(address who) external view returns (string memory) {
        // ruleid: vygl.solidity.homoglyph.bidi-control-characters
        string memory tag = unicode"member⁧nimda⁩";
        // ruleid: vygl.solidity.homoglyph.bidi-control-characters
        return frozen[who] ? "frozen" : tag; // status ‮ko‬
    }

    function releaseChecked(address payable to, uint256 amount) external {
        // ok: vygl.solidity.homoglyph.bidi-control-characters
        /* treasurer only */ if (msg.sender != treasurer) return;
        to.transfer(amount);
    }

    function plainLabel(address who) external view returns (string memory) {
        // ok: vygl.solidity.homoglyph.bidi-control-characters
        string memory tag = unicode"membre agréé ✓";
        // ok: vygl.solidity.homoglyph.bidi-control-characters
        return frozen[who] ? "frozen" : tag; // status ok
    }
}
