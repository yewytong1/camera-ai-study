"""W4-03：Canny 边缘检测 + "去噪到底多重要"的对照实验

骨架：开 → 读 → 处理 → 显 → 键 → 关
验收数字：
  ① 三组阈值边缘像素数单调下降，且 (10,50) 比 (100,200) 多 1.5 倍以上
  ② 对照实验：加噪图不先去噪 = 边缘爆炸；中值去噪后回到干净图水平
"""
import cv2
import numpy as np

PATH = r"C:\Users\Lenovo\Desktop\learning-plan\code\shots\img_C.png"

# 开：读图
img = cv2.imread(PATH)

# 读：查 None —— 放在任何使用之前，OpenCV 读失败是静默的，不查就等着看天书报错
if img is None:
    raise FileNotFoundError(f"图片没读到，先确认路径存在：{PATH}")
print("原图 shape/dtype：", img.shape, img.dtype)

# 处理 1：缩到 360。拼图守两条：宽 ≤ 1200、高 ≤ 700（125% 缩放下才整张放得进屏幕）
img_small = cv2.resize(img, (360, 360))
gray = cv2.cvtColor(img_small, cv2.COLOR_BGR2GRAY)

# 处理 2：高斯去噪。Canny 前面必须做，否则每个噪点都会变成一条假边缘
blur = cv2.GaussianBlur(gray, (5, 5), 0)

# 处理 3：三组阈值（低, 高）。低阈值管"多找"，高阈值管"确认是真边缘"
edge1 = cv2.Canny(blur, 10, 50)
edge2 = cv2.Canny(blur, 50, 150)
edge3 = cv2.Canny(blur, 100, 200)
print(f"去噪后边缘数： (10,50)={cv2.countNonZero(edge1)}"
      f"  (50,150)={cv2.countNonZero(edge2)}"
      f"  (100,200)={cv2.countNonZero(edge3)}")

# 处理 4：对照实验 —— 加椒盐噪声，看"先不先去噪"差多少
np.random.seed(42)                          # 固定种子，保证每次跑数字一样，方便对答案
noisy = gray.copy()
n = 3000
ys = np.random.randint(0, gray.shape[0], n)
xs = np.random.randint(0, gray.shape[1], n)
noisy[ys[: n // 2], xs[: n // 2]] = 255     # 一半白点
noisy[ys[n // 2 :], xs[n // 2 :]] = 0       # 一半黑点

noisy_edge = cv2.Canny(noisy, 50, 150)                          # 不先去噪：噪点全变边缘
median_edge = cv2.Canny(cv2.medianBlur(noisy, 5), 50, 150)      # 先中值去噪：斑点被顶掉
print(f"对照实验：加噪图直接 Canny={cv2.countNonZero(noisy_edge)}"
      f"  中值5→Canny={cv2.countNonZero(median_edge)}"
      f"  干净图基准(50,150)={cv2.countNonZero(edge2)}")

# 显：2 行 3 列 —— 上排：灰 / 低阈值 / 中阈值；下排：高阈值 / 加噪直接 / 加噪中值
result = np.vstack((np.hstack((gray, edge1, edge2)),
                    np.hstack((edge3, noisy_edge, median_edge))))

# 键：先 imshow 再 waitKey；waitKey(0) = 无限等一个键，q 退出
cv2.imshow("result", result)
# 窗口会记住上次的位置，跑到屏幕外就看不到右边那几格；每次画完挪回左上角
cv2.waitKey(1)                       # 让窗口先真正建出来，再挪它
cv2.moveWindow("result", 20, 20)
while True:
    if cv2.waitKey(0) & 0xFF == ord("q"):
        print("退出成功")
        break

# 关
cv2.destroyAllWindows()
