import torch
import torch.nn as nn
import torch.optim as optim

input_image = torch.randn(1, 3, 32, 32)
target = torch.tensor([1]) # 假设正确类别是 1

# 2. 定义一个简单的 CNN 网络
class SimpleCNN(nn.Module):
    def __init__(self):
        super(SimpleCNN, self).__init__()
        # 卷积层（提取特征）
        self.conv = nn.Conv2d(in_channels=3, out_channels=16, kernel_size=3)
        self.relu = nn.ReLU()
        # 池化层（降维）
        self.pool = nn.MaxPool2d(2)
        # 全连接层（分类）
        self.fc = nn.Linear(16 * 15 * 15, 10) # 10个类别

    def forward(self, x):
        x = self.conv(x)
        x = self.relu(x)
        x = self.pool(x)
        x = x.view(x.size(0), -1) # 摊平
        x = self.fc(x)
        return x

model = SimpleCNN()
criterion = nn.CrossEntropyLoss() # 损失函数
optimizer = optim.SGD(model.parameters(), lr=0.01) # 优化器

# 3. 训练流程：前向 -> 损失 -> 反向 -> 更新
print("开始前向传播...")
output = model(input_image)

print("计算损失...")
loss = criterion(output, target)
print(f"当前损失值: {loss.item():.4f}")

print("反向传播，计算梯度...")
optimizer.zero_grad() # 清空之前的梯度
loss.backward()       # 反向传播

print("更新参数...")
optimizer.step()

print("🎉 一个完整的训练步骤完成！")