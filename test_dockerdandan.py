# test_dockerdandan.py
"""
Tests for DockerDanDan module.
"""

import unittest
from dockerdandan import DockerDanDan

class TestDockerDanDan(unittest.TestCase):
    """Test cases for DockerDanDan class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = DockerDanDan()
        self.assertIsInstance(instance, DockerDanDan)
        
    def test_run_method(self):
        """Test the run method."""
        instance = DockerDanDan()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
