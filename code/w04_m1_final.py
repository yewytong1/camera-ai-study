import cv2
import sys
import time

"""
必须做到这 6 条：

#	要求
1	打开摄像头，isOpened() 检查，失败给中文提示（用 sys.exit，不是 return）
2	cap.set 设 1280×720，设完打印实际分辨率核对
3	循环 cap.read，检查 ok
4	至少一步处理：灰度 + 高斯 + Canny（阈值写死 50/150 就行）
5	画面上写 FPS，q 退出，退出后 release() + destroyAllWindows()
6	摄像头被占用时程序正常退出，不甩一堆红字
"""

cap =cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    sys.exit("摄像头打开失败")
else :
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
    print("实际分辨率：", int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)),
          "x", int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)))
fps=0
first =time.time()
while True:
    ok,frame= cap.read()
    if ok is False:
        print("没读到帧")
        break
    
    copy =frame.copy()
    gray =cv2.cvtColor(copy,cv2.COLOR_BGR2GRAY)
    gauss =cv2.GaussianBlur(gray,(5,5),0)
    edge =cv2.Canny(gauss,50,150)

    now =time.time()
    if now-first >0:
        fps =(1/(now-first))*0.1+0.9*fps
    first =now
    cv2.putText(edge,f"FPS={fps:.1f}",(10,30),cv2.FONT_HERSHEY_SIMPLEX,1,(255,0,0),2)
    cv2.imshow("re",edge)
    key =cv2.waitKey(1)&0xFF
    if key ==ord("q"):
        print("退出成功")
        break

cap.release()
cv2.destroyAllWindows()