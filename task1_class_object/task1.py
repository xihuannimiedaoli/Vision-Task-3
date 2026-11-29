# TASK 1: 类与对象演示（用游戏角色举例）
# 类就像“原画设定图”，对象就是“实际捏出来的游戏角色”

class Character:
    # 封装：把血量、攻击力包起来，不让外部随便乱改
    def __init__(self, name, hp, attack):
        self.name = name
        self.hp = hp
        self.attack = attack

    def show_info(self):
        print(f"角色：{self.name}，当前血量：{self.hp}")

    def fight(self):
        print(f"{self.name} 发动了普通攻击！")

# 继承：刺客角色，继承了上面设定的基础属性
class Assassin(Character):
    def __init__(self, name, hp, attack, crit_rate):
        super().__init__(name, hp, attack) # 继承父类
        self.crit_rate = crit_rate

    # 多态：刺客的攻击方式和普通角色不同的
    def fight(self):
        print(f"{self.name} 发动了背刺！暴击率高达 {self.crit_rate}%")

# 测试一下
hero = Character("无名氏", 100, 10)
hero.show_info()
hero.fight()

ninja = Assassin("暗影", 80, 15, 50)
ninja.show_info()
ninja.fight()
