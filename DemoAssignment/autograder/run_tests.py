#!/usr/bin/env python3

import unittest
import subprocess
import os
import sys
from gradescope_utils.autograder_utils.json_test_runner import JSONTestRunner
from gradescope_utils.autograder_utils.decorators import weight, number


class TestHelloWorld(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        """Build the student's submission before running tests"""
        cls.build_success = False
        cls.binary_path = None

        # Check if Makefile exists
        if not os.path.exists("Makefile"):
            cls.build_error = "No Makefile found in submission"
            return

        try:
            # Build with cross-compiler
            result = subprocess.run(
                ["make", "CROSS_COMPILE=aarch64-linux-gnu-"],
                capture_output=True,
                text=True,
                timeout=30,
            )

            if result.returncode != 0:
                cls.build_error = f"Build failed with exit code {result.returncode}:\nSTDOUT:\n{result.stdout}\nSTDERR:\n{result.stderr}"
                return

            # Find the binary
            if os.path.exists("bin/main"):
                cls.binary_path = "bin/main"
            elif os.path.exists("main"):
                cls.binary_path = "main"
            else:
                cls.build_error = (
                    "No binary found after build (expected bin/main or main)"
                )
                return

            cls.build_success = True

        except subprocess.TimeoutExpired:
            cls.build_error = "Build timed out after 30 seconds"
        except Exception as e:
            cls.build_error = f"Build failed with exception: {str(e)}"

    @weight(25)
    @number("1.1")
    def test_01_build_success(self):
        """Build compiles successfully"""
        if not self.build_success:
            self.fail(
                f"Build failed: {getattr(self.__class__, 'build_error', 'Unknown error')}"
            )

    @weight(75)
    @number("1.2")
    def test_02_hello_world_output(self):
        """Program outputs 'Hello, World!'"""
        if not self.build_success:
            self.skipTest("Build failed, skipping execution test")

        try:
            # Verify QEMU and rootfs exist
            if not os.path.exists("/usr/bin/qemu-aarch64-static"):
                self.fail("qemu-aarch64-static not found")

            if not os.path.exists("/opt/aarch64-rootfs"):
                self.fail("aarch64 rootfs not found at /opt/aarch64-rootfs")

            # Verify binary exists and is executable
            if not os.path.exists(self.binary_path):
                self.fail(f"Binary not found: {self.binary_path}")

            # Run under QEMU with rootfs
            cmd = ["qemu-aarch64-static", "-L", "/opt/aarch64-rootfs", self.binary_path]
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)

            # Check if QEMU execution was successful
            if result.returncode != 0:
                self.fail(
                    f"Program exited with code {result.returncode}. "
                    f"STDOUT: '{result.stdout}' STDERR: '{result.stderr}'"
                )

            expected_output = "Hello, World!"
            actual_output = result.stdout.strip()

            self.assertEqual(
                actual_output,
                expected_output,
                f"Expected '{expected_output}' but got '{actual_output}'. "
                f"STDERR: '{result.stderr}'",
            )

        except subprocess.TimeoutExpired:
            self.fail("Program execution timed out after 10 seconds")
        except FileNotFoundError as e:
            self.fail(f"Command not found: {e}")
        except Exception as e:
            self.fail(f"Program execution failed with exception: {str(e)}")


if __name__ == "__main__":
    # Ensure we're in the right directory
    if not os.path.exists("Makefile") and os.path.exists("/autograder/source/Makefile"):
        os.chdir("/autograder/source")

    suite = unittest.TestLoader().loadTestsFromTestCase(TestHelloWorld)
    with open("/autograder/results/results.json", "w") as f:
        JSONTestRunner(visibility="visible", stream=f, stdout_visibility="visible").run(
            suite
        )
