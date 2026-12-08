
// SPDX-License-Identifier: MIT
pragma solidity 0.8.24;

import "@openzeppelin/contracts/token/ERC20/ERC20.sol";

contract Token42 is ERC20 {

    constructor() ERC20("42 Academy Token", "42AT") {
        _mint(msg.sender, 1000000 * 10 ** decimals());
    }
}
