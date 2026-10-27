'''
把画图、鼠标、键盘三样合成一个工具：

操作	效果
鼠标左键拖	框选
按 s	保存框内的区域
按 d	在固定位置画一个红框
按 t	写一行字
按 r	清空，回到干净底图
按 q	退出
核心考的是“两张图分开管理”：底图要一直保持干净，它只负责切图；画布上显示框和字，只负责显示。
'''
import os
import cv2
from datetime import datetime
from img_io import save_image 
img = cv2.imread(r"C:\Windows\Web\Wallpaper\Windows\img0.jpg")
if img is None:
    print("没读到图片")
    raise FileNotFoundError

new_img =cv2.resize(img,(1200,750))
path =os.path.join(os.path.dirname(os.path.abspath(__file__)),"shots")
img_copy =new_img.copy()
start_point = None
crop =None

def on_mouse(event, x, y, flags, param):
    global start_point,img_copy,crop
    if event == cv2.EVENT_LBUTTONDOWN:
        # ---- 按下左键：记住起点 ----
        start_point = (x, y)

    elif event ==cv2.EVENT_MOUSEMOVE and start_point is not None:
        img_copy =new_img.copy()
        cv2.rectangle(img_copy,start_point,(x,y),(0,0,255),2)
    
    elif event ==cv2.EVENT_LBUTTONUP:
        if start_point is None:
            return
        
        x1,y1=start_point
        x2,y2=x,y
        x1,x2=min(x1,x2),max(x1,x2)
        y1,y2=min(y1,y2),max(y1,y2)
        img_copy =new_img.copy()
        crop=img_copy[y1:y2,x1:x2]
        
       
        # 松手后画布留在干净状态，方便框下一块
        img_copy = new_img.copy()
        start_point = None
        



cv2.namedWindow("mouse", cv2.WINDOW_NORMAL)   # 必须先建窗口
cv2.setMouseCallback("mouse", on_mouse)       # 再挂回调，名字和窗口一致

while True:
    cv2.imshow("mouse", img_copy) 
    key =cv2.waitKey(1)&0xFF
    if key ==ord("s"):
        if crop is None:
            print("还没框选，先拖一个框")
            continue
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        out_path = os.path.join(path, f"crop{stamp}.png")
         
        # 保存要检查返回值，失败得看得见
        if save_image(out_path, crop):
            print("已保存:", out_path, "| 尺寸:", crop.shape)
        else:
            print("保存失败:", out_path)
       

    elif key ==ord("d"):
         cv2.rectangle(img_copy, (100, 100), (400, 300), (0, 0, 255), 2)
    elif key ==ord("t"):
        cv2.putText(img_copy, "Camera AI Assistant", (100, 700),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 0), 3)
    elif key ==ord("r"):
        img_copy =new_img.copy()
        print("清空")
    elif key ==ord("q"):
        print("退出成功")
        break