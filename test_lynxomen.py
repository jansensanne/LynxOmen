# test_lynxomen.py
"""
Tests for LynxOmen module.
"""

import unittest
from lynxomen import LynxOmen

class TestLynxOmen(unittest.TestCase):
    """Test cases for LynxOmen class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = LynxOmen()
        self.assertIsInstance(instance, LynxOmen)
        
    def test_run_method(self):
        """Test the run method."""
        instance = LynxOmen()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
