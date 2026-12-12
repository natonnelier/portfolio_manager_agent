// SPDX-License-Identifier: MIT
pragma solidity ^0.8.28;

// Minimal ERC-7579 module interfaces (https://eips.ethereum.org/EIPS/eip-7579).
// TODO(phase-3): replace with the interfaces from the chosen account/module kit
// once ADR-0006 picks one, so the modules are tested against the real account.

uint256 constant MODULE_TYPE_VALIDATOR = 1;
uint256 constant MODULE_TYPE_EXECUTOR = 2;
uint256 constant MODULE_TYPE_FALLBACK = 3;
uint256 constant MODULE_TYPE_HOOK = 4;

interface IERC7579Module {
    function onInstall(bytes calldata data) external;
    function onUninstall(bytes calldata data) external;
    function isModuleType(uint256 moduleTypeId) external view returns (bool);
    function isInitialized(address smartAccount) external view returns (bool);
}

interface IERC7579Hook is IERC7579Module {
    function preCheck(address msgSender, uint256 value, bytes calldata msgData)
        external
        returns (bytes memory hookData);
    function postCheck(bytes calldata hookData) external;
}
