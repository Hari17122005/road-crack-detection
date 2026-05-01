"""
Package initialization for src.alerts module
"""

from .telegram_notifier import TelegramNotifier, send_telegram_alert_sync

__all__ = ['TelegramNotifier', 'send_telegram_alert_sync']
