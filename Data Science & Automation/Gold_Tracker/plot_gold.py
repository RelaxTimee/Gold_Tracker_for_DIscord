import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def create_gold_chart():
    # 1. อ่านข้อมูลจาก CSV
    try:
        df = pd.read_csv('gold_history.csv')
        
        # แปลงคอลัมน์ Datetime ให้เป็นรูปแบบวันที่ที่ Python เข้าใจ
        df['Datetime'] = pd.to_datetime(df['Datetime'])
        
        # 2. ตั้งค่าความสวยงามของกราฟ
        sns.set_theme(style="darkgrid")
        plt.figure(figsize=(12, 6))
        
        # 3. วาดเส้นกราฟ (ราคารับซื้อ และ ราคาขายออก)
        sns.lineplot(data=df, x='Datetime', y='Buy', label='Buy Price', marker='o', color='gold')
        sns.lineplot(data=df, x='Datetime', y='Sell', label='Sell Price', marker='s', color='orange')
        
        # 4. ใส่รายละเอียดกราฟ
        plt.title('Gold Price Trend in Thailand', fontsize=16)
        plt.xlabel('Date & Time', fontsize=12)
        plt.ylabel('Price (THB)', fontsize=12)
        plt.legend()
        plt.xticks(rotation=45) # เอียงตัวอักษรวันที่เพื่อให้ไม่อ่านยาก
        
        # 5. บันทึกรูปภาพกราฟ
        plt.tight_layout()
        plt.savefig('gold_trend.png')
        print("📊 สร้างกราฟสำเร็จ! บันทึกไฟล์เป็น 'gold_trend.png' แล้ว")
        plt.show() # แสดงกราฟขึ้นมาบนหน้าจอ


        # เพิ่มส่วนนี้เข้าไปในฟังก์ชัน create_gold_chart
        max_price = df['Sell'].max()
        min_price = df['Sell'].min()

        # วาดเส้นแนวนอนแสดงราคาสูงสุดและต่ำสุด
        plt.axhline(max_price, color='red', linestyle='--', alpha=0.5, label=f'Max: {max_price}')
        plt.axhline(min_price, color='green', linestyle='--', alpha=0.5, label=f'Min: {min_price}')

        # ใส่คำอธิบายจุดที่ราคาสูงสุด (Annotation)
        plt.annotate(f'Peak: {max_price}', 
                     xy=(df['Datetime'].iloc[df['Sell'].idxmax()], max_price),
                     xytext=(10, 10), textcoords='offset points',
                     arrowprops=dict(arrowstyle='->', color='black'))
        
    except Exception as e:
        print(f"❌ เกิดข้อผิดพลาดในการสร้างกราฟ: {e}")

if __name__ == "__main__":
    create_gold_chart()