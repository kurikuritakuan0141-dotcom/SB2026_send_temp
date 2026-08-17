import time
import subprocess
import serial

# Spresenseのポート（環境に合わせて /dev/ttyUSB0 などに変更）
PORT = '/dev/ttyUSB0'
BAUDRATE = 115200

def get_cpu_temp():
    output = subprocess.check_output(["vcgencmd", "measure_temp"]).decode("utf-8")
    return output.replace("temp=", "").replace("'C\n", "").strip()

try:
    ser = serial.Serial(PORT, BAUDRATE, timeout=1)
    time.sleep(2)  # 接続安定化の待機
    print(f"📡 Spresense ({PORT}) との双方向通信を開始しました")

    while True:
        # ① ラズパイからデータを送信
        temp = get_cpu_temp()
        payload = f"TEMP:{temp}\n"
        
        ser.write(payload.encode('utf-8'))
        print(f"📤 送信: {payload.strip()}")
        
        # ② Spresenseからの返信を受信して表示
        time.sleep(0.2)  # 返信が届くまでのわずかな待機
        if ser.in_waiting > 0:
            # 1行分（改行コードまで）読み込む
            response = ser.readline().decode('utf-8').strip()
            print(f"📥 受信 (Spresenseから): {response}")
        else:
            print("⚠️ Spresenseからの返信がありません")
            
        print("-" * 30)
        time.sleep(2)  # 2秒おきに繰り返し

except serial.SerialException as e:
    print(f"❌ シリアルポートが開けません: {e}")
    print("💡 `ls /dev/tty*` でポート名を確認してください")