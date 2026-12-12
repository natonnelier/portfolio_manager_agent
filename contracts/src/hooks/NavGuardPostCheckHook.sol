// SPDX-License-Identifier: MIT
pragma solidity ^0.8.28;

import {IERC7579Hook, MODULE_TYPE_HOOK} from "../interfaces/IERC7579Module.sol";

/// @title NavGuardPostCheckHook
/// @notice ERC-7579 hook that snapshots the account's portfolio value in preCheck and
///         reverts in postCheck if it dropped more than the allowed limit (slippage,
///         sandwich attacks, drain attempts). Limits come from configs/risk_limits.yaml.
/// @dev Skeleton: stores limits on install. Checks fail closed until implemented (phase 3).
contract NavGuardPostCheckHook is IERC7579Hook {
    error NotImplemented();
    error AlreadyInitialized(address account);
    error InvalidConfig();

    struct Config {
        uint16 maxNavDropBps;
        address valuationOracle;
        address[] trackedTokens;
    }

    mapping(address account => Config) internal _configs;

    function onInstall(bytes calldata data) external {
        if (_configs[msg.sender].valuationOracle != address(0)) {
            revert AlreadyInitialized(msg.sender);
        }
        Config memory cfg = abi.decode(data, (Config));
        if (cfg.valuationOracle == address(0) || cfg.maxNavDropBps > 10_000) {
            revert InvalidConfig();
        }
        _configs[msg.sender] = cfg;
    }

    function onUninstall(bytes calldata) external {
        delete _configs[msg.sender];
    }

    function isModuleType(uint256 moduleTypeId) external pure returns (bool) {
        return moduleTypeId == MODULE_TYPE_HOOK;
    }

    function isInitialized(address smartAccount) external view returns (bool) {
        return _configs[smartAccount].valuationOracle != address(0);
    }

    function configOf(address smartAccount) external view returns (Config memory) {
        return _configs[smartAccount];
    }

    function preCheck(address, uint256, bytes calldata) external pure returns (bytes memory) {
        // TODO(phase-3): return abi.encode(navBefore) valued with the oracle.
        revert NotImplemented();
    }

    function postCheck(bytes calldata) external pure {
        // TODO(phase-3): recompute NAV and revert if the drop exceeds maxNavDropBps.
        revert NotImplemented();
    }
}
