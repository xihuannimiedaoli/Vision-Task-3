import cv2
import numpy as np
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(current_dir, 'test.jpg')

img_array = np.fromfile(path, dtype=np.uint8)
img = cv2.imdecode(img_array, cv2.IMREAD_COLOR)

if img is None:
    print("❌ 报错：没找到图片，请检查 test.jpg 是否和代码在同一个文件夹！")
else:
    print("✅ 成功读取图片，开始处理...")

    # TASK 2: 灰度图
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    cv2.imwrite('task2_gray.jpg', gray)

    # TASK 3: 白底变黑底（二值化反向）
    _, thresh = cv2.threshold(gray, 200, 255, cv2.THRESH_BINARY_INV)
    cv2.imwrite('task3_black_bg.jpg', thresh)

    # TASK 4: 单RGB输出（提取红色通道）
    b, g, r = cv2.split(img)
    zeros = np.zeros(b.shape, dtype="uint8")
    only_red = cv2.merge([zeros, zeros, r])
    cv2.imwrite('task4_red_only.jpg', only_red)

    # TASK 5: 文字描边（灰度图->二值化->膨胀->描边）
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
    dilated = cv2.dilate(thresh, kernel, iterations=1)
    
    # 寻找轮廓
    contours, _ = cv2.findContours(dilated, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    # 在另一张原图的拷贝上画轮廓（绿色描边，粗细为2）
    img_contour = img.copy()
    # (0, 255, 0) 代表绿色。如果非要红色，改成 (0, 0, 255)
    cv2.drawContours(img_contour, contours, -1, (0, 255, 0), 2) 
    cv2.imwrite('task5_contour.jpg', img_contour)

    # TASK 6: 向左旋转45度
    rows, cols = img.shape[:2]
    M = cv2.getRotationMatrix2D((cols/2, rows/2), 45, 1)
    rotated = cv2.warpAffine(img, M, (cols, rows))
    cv2.imwrite('task6_rotated.jpg', rotated)

    print("🎉 全部搞定！生成了5张图！去左边看 task5_contour.jpg 是不是绿色描边！")