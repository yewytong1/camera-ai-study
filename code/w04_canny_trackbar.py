import cv2
import os
import time
import sys

# 开：打开摄像头，检查 isOpened，失败给中文提示并退出
cap =cv2.VideoCapture(0, cv2.CAP_DSHOW)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
if not cap.isOpened() :
    print("打开摄像头失败了")
    sys.exit(1)

print("摄像头已经打开")
path =os.path.join(os.path.dirname(os.path.abspath(__file__)),"shots")
fps=0
mode =1
t_prev = time.time()
cv2.namedWindow("result", cv2.WINDOW_AUTOSIZE)  # 不要 NORMAL：NORMAL 会记住上次尺寸，把画面拉变形
# 窗口会记住上次的位置，跑出屏幕就看不见；每次启动挪回左上角
cv2.moveWindow("result", 20, 20)
cv2.createTrackbar("low",  "result", 50, 255, lambda v: None)   # 名字必须和画图窗口一致
cv2.createTrackbar("high", "result", 150, 255, lambda v: None)
# 读：循环 cap.read，检查 ok（读到 None 就 break）
while True:
    ok,frame =cap.read()
    if not ok:
        print("没读到帧")
        break
    
    # 处理：缩放 → 灰度 → 高斯 5×5 → 从滑块读 low/high → Canny
    frame = cv2.resize(frame, (360, 360))
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)

    low  = cv2.getTrackbarPos("low",  "result")   # 每帧现读，不要只在开头读一次
    high = cv2.getTrackbarPos("high", "result")
    canny = cv2.Canny(blur, low, high)
    # 显：把 FPS / 阈值 / 当前模式画在左上角，imshow
    now = time.time()
    delta = now - t_prev
    # 第一帧直接取瞬时值，避免从 0 慢慢往上爬（否则要一两秒才显示真实帧率）
    if delta > 0:
        inst = 1.0 / delta
        fps = inst if fps == 0 else 0.9 * fps + 0.1 * inst
    t_prev = now

    if mode ==1:
        view = frame.copy()
    elif mode ==2:
        view = gray
    else:
        view = canny

    cv2.putText(view, f"FPS: {fps:.1f}  low={low}  high={high}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 2)    
    
    cv2.imshow("result",view)

    # 键：waitKey(1)，1/2/3 切模式，s 存图，q 退出
    key = cv2.waitKey(1) & 0xFF
    if key == ord("q"):
        break
    elif key == ord("s"):
        # 存图：用时间戳命名，避免覆盖
        filename = f"canny_{int(time.time())}.png"
        full = os.path.join(path, filename)
        if cv2.imwrite(full, frame):          # imwrite 失败是静默的，必须查返回值
            print(f"截图已保存：{full}")
        else:
            print(f"截图保存失败（检查目录是否存在）：{full}")
    elif key == ord("1"):
        mode = 1
        print("切换到模式 原图")
    elif key == ord("2"):
        mode = 2
        print("切换到模式 灰度")
    elif key == ord("3"):
        mode = 3
        print("切换到模式 边缘")

# 关：cap.release() + destroyAllWindows()
cap.release() 
cv2.destroyAllWindows()