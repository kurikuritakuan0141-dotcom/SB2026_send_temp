import time
import datetime
import serial
import csv

PORT = '/dev/ttyUSB0'
BAUDRATE = 115200
Sheet_Path = 'temp.csv'

def append_to_csv(word_a, word_b):
    with open(Sheet_Path, mode='a', encoding='utf-8-sig', newline='') as f:
        csv.writer(f).writerow([word_a, word_b])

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
            append_to_csv(now,CPUtemp)
            print("csv書き込み完了")
        except Exception as e:
            print(f"書き込み失敗・原因:{e}")
            
        if ser is not None:
            ser.write(CPUtemp.encode('utf-8'))
            print(f"送信: {CPUtemp}")
            print("送信まで待機")
            time.sleep(0.2)
            if ser.in_waiting > 0:
                response = ser.readline().decode('utf-8').strip()
                print(f"受信: {response}")
            else:
                print("応答がありません")
        else:
            print("送信に失敗")
            
        time.sleep(2)