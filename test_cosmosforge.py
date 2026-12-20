# test_cosmosforge.py
"""
Tests for cosmosforge module.
"""

import unittest
from cosmosforge import cosmosforge

class Testcosmosforge(unittest.TestCase):
    """Test cases for cosmosforge class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = cosmosforge()
        self.assertIsInstance(instance, cosmosforge)
        
    def test_run_method(self):
        """Test the run method."""
        instance = cosmosforge()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
