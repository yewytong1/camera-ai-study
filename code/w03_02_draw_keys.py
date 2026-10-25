import cv2
import os

img =cv2.imread(r"C:\Windows\Web\Wallpaper\Windows\img0.jpg")
path = os.path.join(os.path.dirname(os.path.abspath(__file__)),"shots","draw_01.png")

if img is None:
    print("没读到图片")
    raise FileNotFoundError

cv2.line(img,(1280,1980),(1980,1280),(0,0,255),1)
cv2.rectangle(img,(1280,1280),(1980,1980),(0,0,255),1)
cv2.circle(img,(1680,1680),600,(0,0,255),1)
# 线宽如果时-1，将会把图形内部填充满
cv2.putText(img,"画在这里",(1080,1180),cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,255),1,1)


while True:
    small = cv2.resize(img, None, fx=0.4, fy=0.4)
    cv2.imshow("draw", small) 
    key =cv2.waitKey(0)& 0xff
    
    if key == ord("s"):
        cv2.imwrite(path,img)

    elif key == ord("q"):
        print("已退出")
        break
cv2.destroyAllWindows()