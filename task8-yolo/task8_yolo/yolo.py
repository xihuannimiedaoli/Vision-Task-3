from ultralytics import YOLO

print("正在加载模型...")
model = YOLO("yolo11n.pt")

print("正在识别图片...")
results = model("https://ultralytics.com/images/bus.jpg", save=True)

print("🎉 识别完成！去左侧找 runs/detect/predict 文件夹看结果！")