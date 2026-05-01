"""
Unit tests for utilities
"""

import unittest
from src.utils.helpers import validate_ip_address, get_frame_stats, get_severity_action


class TestHelpers(unittest.TestCase):
    """Test cases for helper functions"""
    
    def test_validate_ip_address_valid(self):
        """Test IP validation for valid IPs"""
        self.assertTrue(validate_ip_address("192.168.1.1"))
        self.assertTrue(validate_ip_address("10.0.0.1"))
        self.assertTrue(validate_ip_address("255.255.255.255"))
    
    def test_validate_ip_address_invalid(self):
        """Test IP validation for invalid IPs"""
        self.assertFalse(validate_ip_address("256.1.1.1"))
        self.assertFalse(validate_ip_address("1.1.1"))
        self.assertFalse(validate_ip_address("abc.def.ghi.jkl"))
    
    def test_get_frame_stats(self):
        """Test frame statistics calculation"""
        stats = get_frame_stats(100, 25)
        
        self.assertEqual(stats['total'], 100)
        self.assertEqual(stats['detected'], 25)
        self.assertEqual(stats['percentage'], 25.0)
        self.assertEqual(stats['clean'], 75)
    
    def test_get_severity_action(self):
        """Test severity action planning"""
        action = get_severity_action("Severe")
        self.assertIn("Immediate", action)
        
        action = get_severity_action("Moderate")
        self.assertIn("Schedule", action)
        
        action = get_severity_action("Minor")
        self.assertIn("Monitor", action)


if __name__ == '__main__':
    unittest.main()
