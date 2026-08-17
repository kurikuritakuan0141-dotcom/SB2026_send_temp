import time
import subprocess
import serial

PORT = '/dev/ttyACM0'
BAUDRATE = 115200

def get_temp():
    output = subprocess.check_output(["vcgencmd", "measure_temp"]).decode("utf-8")
    return output.replace("temp=", "").replace("'C\n", "").strip()

try:
    ser = serial.Serial(PORT, BAUDRATE, timeout=1)
    time.sleep(2)  # 接続安定化の待機
    print(f"📡 Spresense ({PORT}) への通信を開始しました")

    while True:
        temp = get_cpu_temp()
        payload = f"TEMP:{temp}\n"
        
        ser.write(payload.encode('utf-8'))
        print(f"📤 送信: {payload.strip()}")
        
        time.sleep(2)  # 2秒おきに送信ん

except serial.SerialException as e:
    print(f"❌ シリアルポートが開けません: {e}")
    print("💡 `ls /dev/tty*` でポート名を確認してください")
