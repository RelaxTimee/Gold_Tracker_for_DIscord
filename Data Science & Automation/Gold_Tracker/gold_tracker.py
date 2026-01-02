import requests
import pandas as pd
from datetime import datetime
import os

# 1. ฟังก์ชันส่งการแจ้งเตือนไปยัง Discord
def send_notification(buy, sell):
    # วาง URL ของ Discord Webhook ที่คุณสร้างไว้ตรงนี้
    webhook_url = "https://discord.com/api/webhooks/1456533047859085498/qRW18RDyM0rWTODRv6dGOpH0DWW_hgW092Y0M9Huq9t-lO3MSjbFTni4vxuES2DIsKJV" 
    
    payload = {
        "embeds": [{
            "title": "💰 อัปเดตราคาทองคำวันนี้",
            "description": "รายงานราคาทองคำแท่งล่าสุดจากสมาคมค้าทองคำ",
            "color": 15844367,  # สีทอง (Gold Hex)
            "fields": [
                {"name": "💵 ราคารับซื้อ", "value": f"**{buy}** บาท", "inline": True},
                {"name": "🏷️ ราคาขายออก", "value": f"**{sell}** บาท", "inline": True}
            ],
            "footer": {
                "text": f"บันทึกข้อมูลเมื่อ: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
            }
        }]
    }
    
    try:
        # Discord ใช้การส่งแบบ JSON และคืนค่า 204 เมื่อสำเร็จ
        r = requests.post(webhook_url, json=payload, timeout=15)
        if r.status_code == 204:
            print("📲 ส่งการแจ้งเตือนเข้า Discord เรียบร้อย!")
        else:
            print(f"❌ ส่งไม่สำเร็จ (Status Code: {r.status_code})")
    except Exception as e:
        print(f"⚠️ เกิดข้อผิดพลาดในการส่ง Discord: {e}")

# 2. ฟังก์ชันหลักสำหรับดึงข้อมูลและบันทึกไฟล์
def track_gold_final():
    # ใช้ API ราคาทองคำสำหรับปี 2026
    url = "https://api.chnwt.dev/thai-gold-api/latest"
    
    print("⏳ กำลังเริ่มดึงข้อมูลราคาทอง...")
    buy_price, sell_price = None, None
    
    try:
        # พยายามดึงราคาจาก API
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            data = response.json()
            buy_price = data['response']['price']['gold_bar']['buy']
            sell_price = data['response']['price']['gold_bar']['sell']
        else:
            raise Exception("เซิร์ฟเวอร์ API ไม่ตอบสนอง")
            
    except Exception as e:
        print(f"🔄 API หลักขัดข้อง ({e})... กำลังใช้ค่าจำลองเพื่อทดสอบระบบ")
        # ค่าจำลองสำหรับทดสอบ (Debugging Mode)
        buy_price, sell_price = "44500", "44600"

    # --- ส่วนบันทึกข้อมูลลง CSV (Data Persistence) ---
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    df = pd.DataFrame([[now, buy_price, sell_price]], columns=['Datetime', 'Buy', 'Sell'])
    
    file_path = 'gold_history.csv'
    # ถ้าไม่มีไฟล์ให้สร้างใหม่พร้อม Header ถ้ามีแล้วให้บันทึกต่อท้าย (Append)
    if not os.path.isfile(file_path):
        df.to_csv(file_path, index=False)
    else:
        df.to_csv(file_path, mode='a', header=False, index=False)
        
    print(f"✅ บันทึกสำเร็จ! [{now}] ราคาซื้อ: {buy_price} | ราคาขาย: {sell_price}")
    print(f"💾 ข้อมูลถูกจัดเก็บใน {file_path}")
    
    # 3. สั่งส่งการแจ้งเตือน
    send_notification(buy_price, sell_price)

if __name__ == "__main__":
    track_gold_final()