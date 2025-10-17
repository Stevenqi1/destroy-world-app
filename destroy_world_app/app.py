from flask import Flask, render_template, jsonify
import random
import time
from threading import Thread, Event
import os

app = Flask(__name__)

# 全局变量，用于控制消息生成
is_running = False
stop_event = Event()

@app.route('/')
def index():
    """主页面"""
    return render_template('index.html')

@app.route('/start')
def start_messages():
    """开始生成消息"""
    global is_running, stop_event
    
    if is_running:
        return jsonify({'status': 'already_running'})
    
    is_running = True
    stop_event.clear()
    
    # 在新线程中生成消息
    thread = Thread(target=generate_messages)
    thread.daemon = True
    thread.start()
    
    return jsonify({'status': 'started'})

@app.route('/stop')
def stop_messages():
    """停止生成消息"""
    global is_running, stop_event
    
    if not is_running:
        return jsonify({'status': 'not_running'})
    
    is_running = False
    stop_event.set()
    
    return jsonify({'status': 'stopped'})

def generate_messages():
    """生成消息的函数"""
    global is_running, stop_event
    
    while is_running and not stop_event.is_set():
        time.sleep(0.1)

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))