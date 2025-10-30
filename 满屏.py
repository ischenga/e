import random
import tkinter as tk

def show_warm_tip(tip):
    window = tk.Toplevel()
    window.title("温馨提示")
    bg_colors = [
        'lightpink', 'skyblue', 'lightgreen', 'lavender',
        'lightyellow', 'plum', 'coral', 'bisque', 'aquamarine',
        'mistyrose', 'honeydew', 'lavenderblush', 'oldlace'
    ]
    bg = random.choice(bg_colors)
    tk.Label(
        window,
        text=tip,
        bg=bg,
        font=("微软雅黑", 16),
        width=30,
        height=3
    ).pack(pady=10)
    tk.Button(
        window,
        text="好的",
        command=window.destroy,
        font=("微软雅黑", 12)
    ).pack(pady=5)
    window.attributes('-topmost', True)
    # 随机位置
    x = random.randint(50, 2000)
    y = random.randint(50, 1000)
    window.geometry(f"+{x}+{y}")

def schedule_poppups(tips, interval=100, count=10):
    if count > 0:
        tip_text = random.choice(tips)
        show_warm_tip(tip_text)
        root.after(interval, schedule_poppups, tips, interval, count - 1)

def main():
    global root
    root = tk.Tk()
    root.withdraw()  # 隐藏主窗口
    tips = [
        "请注意休息！",
        "多喝水哦~",
        "记得活动一下！",
        "保护眼睛很重要！",
        "工作辛苦了！",
        "保持好心情！",
        "注意坐姿！",
        "记得保存工作！"
    ]
    # 每隔xxx毫秒弹出一个，共xxx个
    schedule_poppups(tips, interval=50, count=100)
    root.mainloop()

if __name__ == "__main__":
    main()