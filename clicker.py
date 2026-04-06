import tkinter as tk
from tkinter import ttk, messagebox
import threading
import time
from pynput.mouse import Button, Controller
from pynput.keyboard import Listener, KeyCode

# 鼠标控制
mouse = Controller()
clicking = False  # 连点状态
delay = 0.01  # 默认点击间隔

# 点击核心函数
def click_task():
    while True:
        if clicking:
            mouse.click(Button.left, 1)
        time.sleep(delay)

# 开始点击
def start_click():
    global clicking
    clicking = True
    status_label.config(text="✅ 状态：正在连点", foreground="green")

# 停止点击（供按钮和按键调用）
def stop_click():
    global clicking
    clicking = False
    status_label.config(text="⏸️ 状态：已停止", foreground="red")

# 监听 E 键按下
def on_key_press(key):
    try:
        # 按 E 键停止连点
        if key == KeyCode(char='e'):
            stop_click()
    except:
        pass

# 更新点击速度
def update_speed():
    global delay
    try:
        new_speed = float(speed_entry.get())
        if new_speed < 0.001:
            new_speed = 0.001
        delay = new_speed
        messagebox.showinfo("成功", f"速度已设置为 {delay} 秒/次")
    except:
        messagebox.showerror("错误", "请输入有效数字！")

# ==================== GUI 界面 ====================
root = tk.Tk()
root.title("📌 图形化连点器 - 按E停止")
root.geometry("380x240")
root.resizable(False, False)

# 标题
title_label = ttk.Label(root, text="鼠标连点器", font=("微软雅黑", 16, "bold"))
title_label.pack(pady=8)

# 提示 E 键
tip_label = ttk.Label(root, text="💡 快捷停止：按键盘 E 键 一键停止", font=("微软雅黑", 10))
tip_label.pack()

# 状态显示
status_label = ttk.Label(root, text="⏸️ 状态：已停止", font=("微软雅黑", 12), foreground="red")
status_label.pack(pady=5)

# 速度调节
frame = ttk.Frame(root)
frame.pack(pady=5)

speed_label = ttk.Label(frame, text="点击间隔(秒)：")
speed_label.grid(row=0, column=0)

speed_entry = ttk.Entry(frame, width=10)
speed_entry.insert(0, "0.01")
speed_entry.grid(row=0, column=1, padx=5)

set_btn = ttk.Button(frame, text="应用速度", command=update_speed)
set_btn.grid(row=0, column=2)

# 控制按钮
btn_frame = ttk.Frame(root)
btn_frame.pack(pady=15)

start_btn = ttk.Button(btn_frame, text="▶ 开始连点", command=start_click, width=12)
start_btn.grid(row=0, column=0, padx=10)

stop_btn = ttk.Button(btn_frame, text="⏹ 停止连点", command=stop_click, width=12)
stop_btn.grid(row=0, column=1, padx=10)

# 启动后台点击线程
click_thread = threading.Thread(target=click_task, daemon=True)
click_thread.start()

# 启动键盘监听线程（监听 E 键）
key_listener = Listener(on_press=on_key_press)
key_listener.daemon = True
key_listener.start()

# 运行窗口
root.mainloop()