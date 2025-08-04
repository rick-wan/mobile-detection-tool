#!/usr/bin/env python3
"""
简单的HTTP服务器，用于本地测试
使用方法：python server.py
然后在手机浏览器中访问：http://你的电脑IP:8000
"""

import http.server
import socketserver
import socket
import webbrowser
import os

def get_local_ip():
    """获取本机IP地址"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "127.0.0.1"

def start_server():
    """启动HTTP服务器"""
    PORT = 8000
    Handler = http.server.SimpleHTTPRequestHandler
    
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        local_ip = get_local_ip()
        print(f"🚀 服务器已启动!")
        print(f"📱 手机访问地址: http://{local_ip}:8000")
        print(f"💻 电脑访问地址: http://localhost:8000")
        print(f"📋 确保手机和电脑在同一个WiFi网络下")
        print(f"⏹️  按 Ctrl+C 停止服务器")
        
        try:
            # 自动打开浏览器
            webbrowser.open(f"http://localhost:{PORT}")
            httpd.serve_forever()
        except KeyboardInterrupt:
            print(f"\n🛑 服务器已停止")

if __name__ == "__main__":
    start_server() 