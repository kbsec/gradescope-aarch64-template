#!/usr/bin/env python3

import unittest
import subprocess
import os
from gradescope_utils.autograder_utils.decorators import weight, number

class TestExample(unittest.TestCase):
    """Example test case showing gradescope-utils features"""

    @classmethod
    def setUpClass(cls):
        """Set up test environment"""
        cls.binary_exists = os.path.exists('../bin/main') or os.path.exists('../main')

    @weight(5)
    @number("1.1")
    def test_binary_exists(self):
        """Binary file exists after compilation"""
        self.assertTrue(self.binary_exists, "Compiled binary not found")

    @weight(10)
    @number("1.2")
    def test_program_runs(self):
        """Program executes without crashing"""
        if not self.binary_exists:
            self.skipTest("Binary not found")

        binary_path = '../bin/main' if os.path.exists('../bin/main') else '../main'

        try:
            result = subprocess.run(
                ['qemu-aarch64', binary_path],
                capture_output=True,
                text=True,
                timeout=5
            )
            # Just check that it doesn't crash (exit code 0)
            self.assertEqual(result.returncode, 0, "Program crashed or returned non-zero exit code")
        except subprocess.TimeoutExpired:
            self.fail("Program execution timed out")

if __name__ == '__main__':
    unittest.main()