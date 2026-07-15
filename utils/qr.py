"""Gera QR Codes como imagens PIL, sem depender de serviços externos."""
import io
import base64
import qrcode


def gerar_qrcode_base64(url: str, box_size: int = 8) -> str:
    qr = qrcode.QRCode(border=1, box_size=box_size)
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="#101826", back_color="#FFFFFF")
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return base64.b64encode(buf.getvalue()).decode()
