# test_vortexkernel.py
"""
Tests for VortexKernel module.
"""

import unittest
from vortexkernel import VortexKernel

class TestVortexKernel(unittest.TestCase):
    """Test cases for VortexKernel class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = VortexKernel()
        self.assertIsInstance(instance, VortexKernel)
        
    def test_run_method(self):
        """Test the run method."""
        instance = VortexKernel()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
