from ultralytics import YOLO

# 加载 YOLO11 预训练模型
model = YOLO("yolo11n.pt")

# 开始极速训练，用官方的 8 张图微型数据集，跑 10 轮
model.train(data="coco8.yaml", epochs=10, imgsz=320)

print("训练完成！")