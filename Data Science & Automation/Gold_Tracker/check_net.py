import socket
try:
    print("🔍 กำลังเช็คว่าคอมพิวเตอร์เจอ Line ไหม...")
    ip = socket.gethostbyname('notify-api.line.me')
    print(f"✅ เจอแล้ว! IP ของ Line คือ: {ip}")
except Exception as e:
    print(f"❌ หาไม่เจอจริงด้วย: {e}")
    print("💡 แนะนำ: ลองเปลี่ยนเน็ต (Hotspot) หรือเช็ค Firewall ครับ")