# AWTK Python 项目使用指南

## 在PyCharm中使用AWTK的完整流程

### 1. 环境准备

#### 1.1 安装AWTK
AWTK是一个开源的GUI框架，支持多种编程语言。对于Python，需要先安装AWTK核心库：

```bash
# 克隆AWTK仓库
git clone https://github.com/zlgopen/awtk.git
cd awtk

# 编译安装
scons
sudo scons install
```

#### 1.2 安装Python绑定
```bash
# 安装Python绑定
cd awtk/bindings/python
python setup.py install
```

### 2. PyCharm项目配置

#### 2.1 创建新项目
1. 打开PyCharm
2. 创建新项目或打开现有项目
3. 配置Python解释器（建议使用虚拟环境）

#### 2.2 配置项目结构
```
awtk_project/
├── src/
│   ├── main.py          # 主程序
│   ├── ui/              # UI文件
│   │   ├── main_window.py
│   │   └── dialogs.py
│   └── resources/       # 资源文件
│       ├── images/
│       └── themes/
├── requirements.txt
└── README.md
```

### 3. 基本使用示例

#### 3.1 创建主窗口
```python
import awtk

class MainWindow:
    def __init__(self):
        self.window = awtk.Window()
        self.window.set_title("AWTK Python Demo")
        self.window.set_size(800, 600)
        
    def run(self):
        self.window.show()
        awtk.run()
```

#### 3.2 添加控件
```python
# 创建按钮
button = awtk.Button(self.window)
button.set_text("Click Me")
button.set_position(100, 100)
button.set_size(100, 40)

# 创建标签
label = awtk.Label(self.window)
label.set_text("Hello AWTK!")
label.set_position(100, 200)
```

### 4. 调试和运行

#### 4.1 在PyCharm中运行
1. 右键点击main.py
2. 选择"Run 'main'"
3. 或使用快捷键Shift+F10

#### 4.2 调试配置
1. 点击"Edit Configurations"
2. 添加Python配置
3. 设置脚本路径为main.py
4. 配置环境变量（如需要）

### 5. 常见问题解决

#### 5.1 找不到awtk模块
- 确保AWTK已正确安装
- 检查Python路径配置
- 重启PyCharm

#### 5.2 运行时错误
- 检查AWTK库版本兼容性
- 查看控制台错误信息
- 确保所有依赖已安装

### 6. 高级功能

#### 6.1 事件处理
```python
def on_button_click(self, event):
    print("Button clicked!")
    
button.on_click = on_button_click
```

#### 6.2 布局管理
```python
# 使用网格布局
layout = awtk.GridLayout()
layout.add_widget(button, 0, 0)
layout.add_widget(label, 1, 0)
```

### 7. 项目部署

#### 7.1 打包应用
```bash
# 使用PyInstaller
pip install pyinstaller
pyinstaller --onefile main.py
```

#### 7.2 分发
- 确保目标机器安装了AWTK运行时
- 包含所有必要的资源文件
- 测试在不同平台上的兼容性

## 注意事项

1. AWTK需要系统级安装，不仅仅是Python包
2. 在Linux上可能需要安装额外的系统依赖
3. 确保PyCharm使用正确的Python解释器
4. 建议使用虚拟环境管理依赖

## 参考资源

- [AWTK官方文档](https://github.com/zlgopen/awtk)
- [AWTK Python绑定](https://github.com/zlgopen/awtk-bindings)
- [PyCharm官方文档](https://www.jetbrains.com/pycharm/)