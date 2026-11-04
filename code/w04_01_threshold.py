import cv2
import numpy as np

# gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# _, th1 = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)      # 固定阈值
# _, th2 = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)  # 自动算
# th3 = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
#                             cv2.THRESH_BINARY, 11, 2)           # 局部阈值
# 开：读图
img = cv2.imread(r"C:\Users\Lenovo\Desktop\learning-plan\code\shots\img_C.png")

# 读：确认 shape / dtype，imread 查 None
if img is None:
    print("读取失败")
    raise FileNotFoundError
else:
    print("尺寸，形状：",img.shape)
    print("类型：",img.dtype)
new_img =cv2.resize(img,(300,300))
# 处理：灰度 → 三种阈值
gray =cv2.cvtColor(new_img,cv2.COLOR_BGR2GRAY)
print("尺寸，形状：",gray.shape)
print("类型：",gray.dtype)
_,th1 =cv2.threshold(gray,127,255,cv2.THRESH_BINARY)
_,th2 =cv2.threshold(gray,0,255,cv2.THRESH_BINARY+cv2.THRESH_OTSU)
print("自动阈值：",_)
th3 =cv2.adaptiveThreshold(gray,255,cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                           cv2.THRESH_BINARY,11,2)

print("非零占比：", round((th1>0).mean(), 3), round((th2>0).mean(), 3), round((th3>0).mean(), 3))
# 显：四种结果拼成一张图（hstack，记得宽度可能不等，要 resize 统一）

result =np.hstack((gray,th1,th2,th3))

# 键：waitKey 后 q 退出
while True:
    
    cv2.imshow("threshold",result)
    key =cv2.waitKey(0)& 0xFF
    if key ==ord("q"):
        print("退出")
        break

# 关：destroyAllWindows

cv2.destroyAllWindows()
