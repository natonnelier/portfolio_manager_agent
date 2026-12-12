// SPDX-License-Identifier: MIT
pragma solidity ^0.8.28;

import {IERC7579Hook, MODULE_TYPE_HOOK} from "../interfaces/IERC7579Module.sol";

/// @title SanctionsPreCheckHook
/// @notice ERC-7579 hook that blocks executions touching sanctioned addresses (OFAC list
///         via an on-chain sanctions oracle). See docs/features/smart-account.md.
/// @dev Skeleton: install/uninstall bookkeeping only. preCheck fails closed until the
///      calldata decoding and oracle lookup are implemented (phase 3).
contract SanctionsPreCheckHook is IERC7579Hook {
    error NotImplemented();
    error AlreadyInitialized(address account);

    /// @notice Sanctions oracle configured per smart account.
    mapping(address account => address oracle) public sanctionsOracle;

    function onInstall(bytes calldata data) external {
        if (sanctionsOracle[msg.sender] != address(0)) revert AlreadyInitialized(msg.sender);
        sanctionsOracle[msg.sender] = abi.decode(data, (address));
    }

    function onUninstall(bytes calldata) external {
        delete sanctionsOracle[msg.sender];
    }

    function isModuleType(uint256 moduleTypeId) external pure returns (bool) {
        return moduleTypeId == MODULE_TYPE_HOOK;
    }

    function isInitialized(address smartAccount) external view returns (bool) {
        return sanctionsOracle[smartAccount] != address(0);
    }

    function preCheck(address, uint256, bytes calldata) external pure returns (bytes memory) {
        // TODO(phase-3): decode execute()/executeBatch() targets and recipients and
        // revert if the oracle flags any of them.
        revert NotImplemented();
    }

    function postCheck(bytes calldata) external pure {}
}
