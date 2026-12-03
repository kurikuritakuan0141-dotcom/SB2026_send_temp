import time
import datetime
import serial


PORT = '/dev/ttyUSB0'
BAUDRATE = 115200

try:
    ser = serial.Serial(PORT, BAUDRATE, timeout=1)
    time.sleep(2)  # 接続安定化の待機
    print(f" ({PORT}) で双方向通信を開始")
except serial.SerialException as e:
    print("双方向通信に失敗しました")
    ser = None

    while True:
        print("温度取得開始")
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open("/sys/class/thermal/thermal_zone0/temp", "r") as f:
            CPUtemp = f.read().strip()
        print("温度取得完了・"f"{now}, {CPUtemp}℃")
            
        try:
            ser.write(CPUtemp.encode('utf-8'))
            print(f"送信: {CPUtemp}")
            print("送信まで待機")
            time.sleep(0.2)
            if ser.in_waiting > 0:
                response = ser.readline().decode('utf-8').strip()
                print(f"受信: {response}")
            else:
                   print("応答がありません")
        except serial.SerialException as e:
            print("送信に失敗しました")
                
