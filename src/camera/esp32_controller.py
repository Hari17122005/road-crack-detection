"""
ESP32 controller module for managing autonomous vehicle commands
"""

import logging
import requests
import time
from src.core.config import ESP32_CONTROLLER_IP, ESP32_TIMEOUT

logger = logging.getLogger(__name__)


class ESP32Controller:
    """Controls ESP32 microcontroller for vehicle movement"""

    def __init__(self, ip=None, timeout=None):
        """
        Initialize ESP32 controller
        
        Args:
            ip (str): ESP32 IP address
            timeout (int): Request timeout in seconds
        """
        self.ip = ip or ESP32_CONTROLLER_IP
        self.timeout = timeout or ESP32_TIMEOUT

    def send_command(self, cmd):
        """
        Send command to ESP32
        
        Args:
            cmd (str): Command code (F/B/L/R/S/GPS)
            
        Returns:
            str: Response from ESP32
        """
        try:
            url = f"{self.ip}/?cmd={cmd}"
            response = requests.get(url, timeout=self.timeout)
            result = response.text.strip()
            logger.info(f"Command sent: {cmd} | Response: {result}")
            return result
        except requests.Timeout:
            logger.error(f"Command timeout: {cmd}")
            return "0"
        except requests.RequestException as e:
            logger.error(f"Failed to send command {cmd}: {e}")
            return "0"

    def forward(self):
        """Move forward"""
        return self.send_command("F")

    def backward(self):
        """Move backward"""
        return self.send_command("B")

    def left(self):
        """Turn left"""
        return self.send_command("L")

    def right(self):
        """Turn right"""
        return self.send_command("R")

    def stop(self):
        """Stop movement"""
        return self.send_command("S")

    def get_gps(self):
        """
        Get GPS coordinates
        
        Returns:
            tuple: (latitude, longitude) or (None, None) on error
        """
        try:
            response = self.send_command("GPS")
            if response and response != "0":
                lat, lon = map(float, response.split(","))
                logger.info(f"GPS: {lat}, {lon}")
                return lat, lon
        except (ValueError, AttributeError) as e:
            logger.error(f"Failed to parse GPS: {e}")
        return None, None

    def execute_sequence(self, commands, delay=1.0):
        """
        Execute a sequence of commands
        
        Args:
            commands (list): List of command strings
            delay (float): Delay between commands in seconds
            
        Returns:
            list: List of responses
        """
        responses = []
        for cmd in commands:
            response = self.send_command(cmd)
            responses.append(response)
            time.sleep(delay)
        return responses

    def health_check(self):
        """
        Check if ESP32 is responsive
        
        Returns:
            bool: True if responsive
        """
        try:
            response = self.send_command("S")
            return response != "0"
        except Exception as e:
            logger.error(f"Health check failed: {e}")
            return False
