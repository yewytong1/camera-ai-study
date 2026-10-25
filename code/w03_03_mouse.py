# -*- coding: utf-8 -*-
"""
W3 · Day2：鼠标框选 + 截图保存
==========================================================================
玩法：
    按住鼠标左键拖出一个框 → 松开 → 框住的那块自动存到 shots\crop_时间戳.png
    按 r 清空重画
    按 q 退出

这一节真正学的是「回调函数」：
    你不需要写循环去问"鼠标在哪"，只要把 on_mouse 交给 OpenCV，
    鼠标每动一下、每按一次，OpenCV 就自动调用它一次。这叫"事件驱动"。

三条规律（踩过坑才记住的）：
    1) 必须先 namedWindow 建窗口，才能 setMouseCallback；否则报
       (-27:Null pointer) NULL window
    2) 窗口名在 namedWindow / setMouseCallback / imshow 三处必须一模一样
    3) 回调里要改外面的变量，必须 global；拖动时要"先 copy 干净底图再画框"，
       否则每一帧的框会叠在上一帧上，越画越黑
"""

import os
from datetime import datetime

import cv2

from img_io import save_image   # 中文路径也能存，比 cv2.imwrite 稳

# ---------------------------------------------------------------------------
# 1. 准备底图
# ---------------------------------------------------------------------------
# 原壁纸 3840×2400 太大，窗口装不下（屏幕只有 1920×1080），先缩到工作尺寸
img = cv2.imread(r"C:\Windows\Web\Wallpaper\Windows\img0.jpg")
if img is None:                       # 坑：imread 失败只返回 None，不报错
    print("没读到图片")
    raise FileNotFoundError

# 工作图：后面所有坐标都基于它，所以显示和切片用的是同一套坐标系（省掉换算）
new_img = cv2.resize(img, (1200, 750))

SHOT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "shots")

# ---------------------------------------------------------------------------
# 2. 回调要用的状态，必须放在函数【外面】初始化
# ---------------------------------------------------------------------------
start_point = None            # 按下的起点；None 表示"现在没在拖"
img_copy = new_img.copy()     # 画布：底图 + 临时画的框（显示用的就是它）


def on_mouse(event, x, y, flags, param):
    """
    鼠标回调。这五个参数顺序是 OpenCV 定死的，不能改：
        event : 发生了什么事件（按下 / 移动 / 松开 ...）
        x, y  : 鼠标当前坐标（注意是 x 在前，和 shape 的 (高, 宽) 反过来）
        flags : 有没有按住 Ctrl/Shift 之类的修饰键
        param : setMouseCallback 传进来的自定义数据，这里没用
    """
    global start_point, img_copy      # 要改外面的变量，必须声明 global

    if event == cv2.EVENT_LBUTTONDOWN:
        # ---- 按下左键：记住起点 ----
        start_point = (x, y)
        print(f"按下左键({start_point})")

    elif event == cv2.EVENT_MOUSEMOVE and start_point is not None:
        # ---- 拖动中：实时画"橡皮筋"框 ----
        # 关键：每次都用干净底图重新 copy 一份再画，
        # 不然框会一层层叠在上一帧的画面上，越拖越糊
        img_copy = new_img.copy()
        cv2.rectangle(img_copy, start_point, (x, y), (0, 0, 255), 1)

    elif event == cv2.EVENT_LBUTTONUP:
        # ---- 松开左键：切出框内的图并保存 ----
        if start_point is None:       # 保护：没有按下过就直接松手（快速单击）
            print("没有起点，忽略这次松开")
            return

        # 规范化：拖拽方向可能是右下往左上，那样 x2<x1，切片会得到空数组
        # min/max 一夹，保证 x1<x2、y1<y2
        x1, x2 = min(start_point[0], x), max(start_point[0], x)
        y1, y2 = min(start_point[1], y), max(start_point[1], y)
        print(f"释放左键，框的范围 x:{x1}~{x2}  y:{y1}~{y2}")

        if x2 - x1 < 2 or y2 - y1 < 2:        # 太小（手抖点了一下）就不存
            print("框太小，忽略")
            start_point = None
            return

        # 从【干净底图】切，不是从 img_copy 切——否则切出来的图上带着红框
        crop = new_img[y1:y2, x1:x2]

        # 时间戳放到最后取，保证每张文件名不同（放开头会互相覆盖）
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        out_path = os.path.join(SHOT_DIR, f"crop_{stamp}.png")

        # 保存要检查返回值，失败得看得见
        if save_image(out_path, crop):
            print("已保存:", out_path, "| 尺寸:", crop.shape)
        else:
            print("保存失败:", out_path)

        # 松手后画布留在干净状态，方便框下一块
        img_copy = new_img.copy()
        start_point = None


# ---------------------------------------------------------------------------
# 3. 建窗口 → 挂回调 → 进循环（顺序不能乱）
# ---------------------------------------------------------------------------
cv2.namedWindow("mouse", cv2.WINDOW_NORMAL)   # 必须先建窗口
cv2.setMouseCallback("mouse", on_mouse)       # 再挂回调，名字和窗口一致

while True:
    cv2.imshow("mouse", img_copy)      # 显示的是画布（带框），不是 new_img
    key = cv2.waitKey(1) & 0xFF        # 1 毫秒，保证拖动时能实时刷新；0 会卡死

    if key == ord("r"):
        img_copy = new_img.copy()      # 清空画布
        start_point = None

    elif key == ord("q"):
        print("已退出")
        break

cv2.destroyAllWindows()
