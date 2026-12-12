// SPDX-License-Identifier: MIT
pragma solidity ^0.8.28;

import {Test} from "forge-std/Test.sol";
import {MODULE_TYPE_HOOK, MODULE_TYPE_VALIDATOR} from "../src/interfaces/IERC7579Module.sol";
import {NavGuardPostCheckHook} from "../src/hooks/NavGuardPostCheckHook.sol";
import {SanctionsPreCheckHook} from "../src/hooks/SanctionsPreCheckHook.sol";

contract HooksTest is Test {
    SanctionsPreCheckHook internal sanctions;
    NavGuardPostCheckHook internal navGuard;
    address internal account = makeAddr("account");
    address internal oracle = makeAddr("oracle");

    function setUp() public {
        sanctions = new SanctionsPreCheckHook();
        navGuard = new NavGuardPostCheckHook();
    }

    function test_ModuleTypes() public view {
        assertTrue(sanctions.isModuleType(MODULE_TYPE_HOOK));
        assertFalse(sanctions.isModuleType(MODULE_TYPE_VALIDATOR));
        assertTrue(navGuard.isModuleType(MODULE_TYPE_HOOK));
    }

    function test_SanctionsInstallUninstall() public {
        vm.prank(account);
        sanctions.onInstall(abi.encode(oracle));
        assertTrue(sanctions.isInitialized(account));

        vm.prank(account);
        sanctions.onUninstall("");
        assertFalse(sanctions.isInitialized(account));
    }

    function test_NavGuardRejectsInvalidConfig() public {
        NavGuardPostCheckHook.Config memory cfg =
            NavGuardPostCheckHook.Config(10_001, oracle, new address[](0));
        vm.prank(account);
        vm.expectRevert(NavGuardPostCheckHook.InvalidConfig.selector);
        navGuard.onInstall(abi.encode(cfg));
    }

    function test_HooksFailClosedUntilImplemented() public {
        vm.expectRevert(SanctionsPreCheckHook.NotImplemented.selector);
        sanctions.preCheck(account, 0, "");
        vm.expectRevert(NavGuardPostCheckHook.NotImplemented.selector);
        navGuard.postCheck("");
    }
}
