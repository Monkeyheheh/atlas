try:
    import plyer
    def notification_send(title, message):
        """Send desktop notification."""
        plyer.notification.notify(title=title, message=message, timeout=5)
except ImportError:
    def notification_send(title, message):
        return "Error: plyer not installed"