# test_apolloserver.py
"""
Tests for apolloserver module.
"""

import unittest
from apolloserver import apolloserver

class Testapolloserver(unittest.TestCase):
    """Test cases for apolloserver class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = apolloserver()
        self.assertIsInstance(instance, apolloserver)
        
    def test_run_method(self):
        """Test the run method."""
        instance = apolloserver()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
