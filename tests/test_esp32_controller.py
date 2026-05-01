"""
Unit tests for ESP32 controller
"""

import unittest
from unittest.mock import Mock, patch
from src.camera.esp32_controller import ESP32Controller


class TestESP32Controller(unittest.TestCase):
    """Test cases for ESP32Controller class"""
    
    def setUp(self):
        """Setup test fixtures"""
        self.controller = ESP32Controller()
    
    @patch('src.camera.esp32_controller.requests.get')
    def test_send_command(self, mock_get):
        """Test sending command to ESP32"""
        mock_response = Mock()
        mock_response.text = "1"
        mock_get.return_value = mock_response
        
        result = self.controller.send_command("F")
        
        self.assertEqual(result, "1")
        mock_get.assert_called_once()
    
    @patch('src.camera.esp32_controller.requests.get')
    def test_forward_command(self, mock_get):
        """Test forward movement"""
        mock_response = Mock()
        mock_response.text = "1"
        mock_get.return_value = mock_response
        
        result = self.controller.forward()
        
        self.assertEqual(result, "1")
    
    @patch('src.camera.esp32_controller.requests.get')
    def test_health_check(self, mock_get):
        """Test health check"""
        mock_response = Mock()
        mock_response.text = "1"
        mock_get.return_value = mock_response
        
        result = self.controller.health_check()
        
        self.assertTrue(result)


if __name__ == '__main__':
    unittest.main()
