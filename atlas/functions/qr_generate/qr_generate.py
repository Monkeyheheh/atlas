try:
    import qrcode
    def qr_generate(text, filepath):
        """Generate QR code and save to file."""
        qr = qrcode.QRCode(version=1, box_size=10, border=5)
        qr.add_data(text)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")
        img.save(filepath)
except ImportError:
    def qr_generate(text, filepath):
        return "Error: qrcode not installed"