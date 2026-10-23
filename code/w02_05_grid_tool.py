'''
五条硬性要求
#	要求	说明
1	参数从命令行读	sys.argv；没给图片路径时打印用法并退出（别让它崩）
2	读不到图要明确报错	imread 返回 None 时打印「读不到图，检查路径」，然后 return
3	不能整除时自动裁齐	这是今天的核心难点，见下
4	输出到独立子目录	shots\grid_3\、shots\grid_5\——不同 N 不能互相覆盖
5	拼回 + 自测	np.array_equal 打印带说明的 True/False
核心难点：整除
壁纸 3840×2400 正好能被 3 整除，但随便一张图不行。我故意给你造了一张测试图：

shots\test_1001x997.png     →  shape (997, 1001, 3)
1001 / 3 = 333.67
997  / 3 = 332.33
两块都除不尽。 所以工具必须：

先算出每块尺寸（向下取整）
把图裁到能整除的大小（裁掉右边多出的几列、下边多出的几行）
把裁掉的行列数打印出来
提示：这个“裁齐”的写法，就是上节课的切片——img[0:h*h, 0:w*w]，其中 h、w 是每块的整数尺寸。

验收三组（自己跑，对数字）
命令	期望
python w02_05_grid_tool.py shots\test_1001x997.png 3	每块 (332, 333, 3)，打印裁掉 2 行 2 列，自测 True
python w02_05_grid_tool.py C:\Windows\Web\Wallpaper\Windows\img0.jpg 5	每块 (480, 768, 3)，裁掉 0，自测 True
不给参数直接跑	打印用法，不报错
第二组还能顺便验证一件事：5×5 = 25 张图能不能都存对。

卡住发报错原文。写完发我，我会按你档案里那三条标准逐条检查——重点看第 2 条：每个 IO 后面有没有检查返回值。'''
import os
import cv2
import sys
import numpy as np

from img_io import save_image


def main():
    if len(sys.argv) < 2:                 # 只有脚本名，说明没给图片
        print("用法: python w02_05_grid_tool.py <图片路径> [宫格数，默认3]")
        return                            # 直接结束，不要往下跑
    n = 3
    if len(sys.argv) > 2: 
        n = int(sys.argv[2])
      
    path =os.path.join(os.path.dirname(os.path.abspath(__file__)),"shots",f"grid_{n}")
    img = cv2.imread(sys.argv[1]) 
    os.makedirs(path, exist_ok=True)

    if img is None:
        print("图片没有读取成功")
        return

    # 每块的整数尺寸：除不尽就向下取整（// 就是整除）
    h = img.shape[0] // n
    w = img.shape[1] // n

    # 裁齐：先把"要丢掉多少"算好存起来，再把右边/下边多出来的切掉
    # 注意顺序——img 被重新赋值后 shape 就变了，所以必须先记住 cut_h / cut_w
    cut_h = img.shape[0] - h * n
    cut_w = img.shape[1] - w * n
    img = img[0:h * n, 0:w * n]

    # 画布和"裁齐后的图"同尺寸，这样才拼得回去
    new = np.zeros_like(img)
    for i in range(n):
        for j in range(n):
            part =img[i*h:i*h+h,j*w:j*w+w]
            Path =os.path.join(path,f"grid_{i}_{j}.png")
            if save_image(Path,part):
                print("已保存:",Path,"大小形状：",part.shape)
            else:
                print("保存失败")
            new[i*h:i*h+h,j*w:j*w+w] =part
    print(f"裁掉 {cut_h} 行 {cut_w} 列")
    save_image(os.path.join(path,"grid_back.png"),new)
    print("自测:",np.array_equal(img,new))

if __name__ =="__main__":
    main()
