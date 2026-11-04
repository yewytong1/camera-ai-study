import cv2
import numpy as np
# 开：读 shots\ 里一张图 → resize 400
img =cv2.imread(r"C:\Users\Lenovo\Desktop\learning-plan\code\shots\img_C.png")

# 读：查 None，打印 shape/dtype
if img is None:
    print("图片读取失败")
    raise FileNotFoundError
else:
    print("尺寸，形状：",img.shape)
    print("类型",img.dtype)
# 处理：灰度 → 造椒盐噪声 → 4 种滤波各跑一遍
new_img =cv2.resize(img,(400,400))
gray =cv2.cvtColor(new_img,cv2.COLOR_BGR2GRAY)
noise = gray.copy()
n = 3000                                   # 撒 3000 个点
ys = np.random.randint(0, gray.shape[0], n)
xs = np.random.randint(0, gray.shape[1], n)
noise[ys[:n//2], xs[:n//2]] = 255           # 一半白点
noise[ys[n//2:], xs[n//2:]] = 0             # 一半黑点


#   1 均值   cv2.blur(img, (5,5))
blur =cv2.blur(noise,(5,5))

#   2 高斯   cv2.GaussianBlur(img, (5,5), 0)
GaussianBlur =cv2.GaussianBlur(noise, (5,5), 0)
#   3 中值   cv2.medianBlur(img, 5)        ← 注意：这里传整数 5，不是 (5,5)
medianBlur =cv2.medianBlur(noise, 5) 
#   4 双边   cv2.bilateralFilter(img, 9, 75, 75)
bilateralFilter = cv2.bilateralFilter(noise, 9, 75, 75)
# 显：原图+噪声图+4 张滤波结果，2×3 拼图（守 1200 宽）
print("均值", np.abs(blur.astype(int)  - gray).mean(),
      "高斯", np.abs(GaussianBlur.astype(int) - gray).mean(),
      "中值", np.abs(medianBlur.astype(int)   - gray).mean(),
      "双边", np.abs(bilateralFilter.astype(int) - gray).mean())
result =np.vstack((np.hstack((gray,blur,GaussianBlur)),
                   np.hstack((noise,medianBlur,bilateralFilter))))

# 键 / 关
while True:
    cv2.imshow("result",result)
    key =cv2.waitKey(0)
    
    if key&0xff ==ord("q"):
        print("退出成功")
        break

cv2.destroyAllWindows()