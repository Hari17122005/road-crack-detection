"""
Telegram notification module for sending alerts and images
"""

import asyncio
import logging
from pathlib import Path
from telegram import Bot
from telegram.error import TelegramError
from src.core.config import TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID, TELEGRAM_ENABLED

logger = logging.getLogger(__name__)


class TelegramNotifier:
    """Handles Telegram alerts and notifications"""

    def __init__(self, token=None, chat_id=None):
        """
        Initialize Telegram notifier
        
        Args:
            token (str): Telegram bot token
            chat_id (str): Telegram chat ID
        """
        self.token = token or TELEGRAM_BOT_TOKEN
        self.chat_id = chat_id or TELEGRAM_CHAT_ID
        self.bot = Bot(token=self.token) if self.token else None
        self.enabled = bool(self.bot and self.chat_id)

    async def send_message(self, text, parse_mode='Markdown'):
        """
        Send text message via Telegram
        
        Args:
            text (str): Message text
            parse_mode (str): Parse mode (Markdown, HTML, etc.)
            
        Returns:
            bool: True if successful
        """
        if not self.enabled:
            logger.warning("Telegram not configured")
            return False
        
        try:
            await self.bot.send_message(
                chat_id=self.chat_id,
                text=text,
                parse_mode=parse_mode
            )
            logger.info("Message sent successfully")
            return True
        except TelegramError as e:
            logger.error(f"Failed to send message: {e}")
            return False

    async def send_photo(self, image_path, caption=None):
        """
        Send image via Telegram
        
        Args:
            image_path (str/Path): Path to image file
            caption (str): Optional caption
            
        Returns:
            bool: True if successful
        """
        if not self.enabled:
            logger.warning("Telegram not configured")
            return False
        
        try:
            image_path = Path(image_path)
            if not image_path.exists():
                logger.error(f"Image not found: {image_path}")
                return False
            
            with open(image_path, 'rb') as photo:
                await self.bot.send_photo(
                    chat_id=self.chat_id,
                    photo=photo,
                    caption=caption
                )
            logger.info(f"Photo sent: {image_path}")
            return True
        except TelegramError as e:
            logger.error(f"Failed to send photo: {e}")
            return False

    async def send_alert(self, detection_percent, detected_count, frame_paths, 
                        latitude=None, longitude=None):
        """
        Send comprehensive alert with detection results
        
        Args:
            detection_percent (float): Percentage of frames with detections
            detected_count (int): Number of frames with detections
            frame_paths (list): List of paths to detected frames
            latitude (float): Optional GPS latitude
            longitude (float): Optional GPS longitude
            
        Returns:
            bool: True if successful
        """
        if not self.enabled:
            logger.warning("Telegram not configured")
            return False
        
        try:
            # Build location text
            location_text = ""
            if latitude and longitude:
                maps_url = f"https://www.google.com/maps/search/?api=1&query={latitude},{longitude}"
                location_text = f"\n🌍 [View Location]({maps_url})"
            
            # Build alert message
            message = (
                "🚨 *Road Damage Alert!*\n\n"
                f"✅ Detected in *{detected_count}* frames\n"
                f"📈 Detection Rate: *{detection_percent:.2f}%*"
                f"{location_text}\n"
                "_Generated from live camera inspection._"
            )
            
            # Send message
            await self.send_message(message)
            
            # Send sample images
            max_images = 5
            for i, path in enumerate(frame_paths[:max_images]):
                await self.send_photo(
                    path,
                    caption=f"Detection {i+1}/{min(len(frame_paths), max_images)}"
                )
            
            return True
        except Exception as e:
            logger.error(f"Failed to send alert: {e}")
            return False

    async def send_location_update(self, latitude, longitude, status="Detection in progress"):
        """
        Send location update
        
        Args:
            latitude (float): GPS latitude
            longitude (float): GPS longitude
            status (str): Status message
            
        Returns:
            bool: True if successful
        """
        if not self.enabled:
            logger.warning("Telegram not configured")
            return False
        
        try:
            message = f"📍 {status}\nLocation: {latitude}, {longitude}"
            return await self.send_message(message)
        except Exception as e:
            logger.error(f"Failed to send location: {e}")
            return False


def send_telegram_alert_sync(text, image_paths=None):
    """
    Synchronous wrapper for sending alerts
    
    Args:
        text (str): Alert message
        image_paths (list): Optional list of image paths
    """
    notifier = TelegramNotifier()
    
    async def _send():
        await notifier.send_message(text)
        if image_paths:
            for path in image_paths:
                await notifier.send_photo(path)
    
    try:
        asyncio.run(_send())
    except Exception as e:
        logger.error(f"Error sending alert: {e}")
