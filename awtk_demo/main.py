#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AWTK Python 示例程序
演示在PyCharm中使用AWTK的基本流程
"""

import sys
import os

# 添加AWTK路径（如果AWTK安装在非标准位置）
# sys.path.append('/usr/local/lib/python3.x/site-packages')

try:
    import awtk
except ImportError:
    print("错误：无法导入AWTK模块")
    print("请确保已正确安装AWTK和Python绑定")
    print("安装步骤：")
    print("1. git clone https://github.com/zlgopen/awtk.git")
    print("2. cd awtk && scons && sudo scons install")
    print("3. cd bindings/python && python setup.py install")
    sys.exit(1)


class AWTKDemoApp:
    """AWTK演示应用程序"""
    
    def __init__(self):
        self.window = None
        self.buttons = []
        self.labels = []
        
    def create_main_window(self):
        """创建主窗口"""
        try:
            # 创建主窗口
            self.window = awtk.Window()
            self.window.set_title("AWTK Python Demo - PyCharm集成")
            self.window.set_size(800, 600)
            self.window.set_position(100, 100)
            
            # 设置窗口属性
            self.window.set_resizable(True)
            self.window.set_min_size(400, 300)
            
            print("主窗口创建成功")
            return True
            
        except Exception as e:
            print(f"创建主窗口失败：{e}")
            return False
    
    def create_widgets(self):
        """创建界面控件"""
        try:
            # 创建标题标签
            title_label = awtk.Label(self.window)
            title_label.set_text("欢迎使用AWTK Python!")
            title_label.set_position(50, 30)
            title_label.set_size(300, 40)
            title_label.set_font_size(18)
            self.labels.append(title_label)
            
            # 创建说明标签
            desc_label = awtk.Label(self.window)
            desc_label.set_text("这是一个在PyCharm中使用AWTK的示例")
            desc_label.set_position(50, 80)
            desc_label.set_size(400, 30)
            self.labels.append(desc_label)
            
            # 创建按钮1
            button1 = awtk.Button(self.window)
            button1.set_text("点击我")
            button1.set_position(50, 150)
            button1.set_size(120, 40)
            button1.on_click = self.on_button1_click
            self.buttons.append(button1)
            
            # 创建按钮2
            button2 = awtk.Button(self.window)
            button2.set_text("退出程序")
            button2.set_position(200, 150)
            button2.set_size(120, 40)
            button2.on_click = self.on_button2_click
            self.buttons.append(button2)
            
            # 创建状态标签
            self.status_label = awtk.Label(self.window)
            self.status_label.set_text("状态：就绪")
            self.status_label.set_position(50, 220)
            self.status_label.set_size(300, 30)
            self.labels.append(self.status_label)
            
            print("界面控件创建成功")
            return True
            
        except Exception as e:
            print(f"创建界面控件失败：{e}")
            return False
    
    def on_button1_click(self, event):
        """按钮1点击事件"""
        print("按钮1被点击")
        self.status_label.set_text("状态：按钮1被点击")
        
    def on_button2_click(self, event):
        """按钮2点击事件"""
        print("退出程序")
        self.status_label.set_text("状态：正在退出...")
        awtk.quit()
    
    def run(self):
        """运行应用程序"""
        try:
            print("启动AWTK演示程序...")
            
            # 创建主窗口
            if not self.create_main_window():
                return False
            
            # 创建界面控件
            if not self.create_widgets():
                return False
            
            # 显示窗口
            self.window.show()
            print("窗口已显示，开始事件循环...")
            
            # 运行事件循环
            awtk.run()
            
            print("程序正常退出")
            return True
            
        except Exception as e:
            print(f"程序运行出错：{e}")
            return False


def main():
    """主函数"""
    print("=" * 50)
    print("AWTK Python 演示程序")
    print("PyCharm集成使用指南")
    print("=" * 50)
    
    # 检查AWTK版本
    try:
        print(f"AWTK版本信息：{awtk.get_version()}")
    except:
        print("无法获取AWTK版本信息")
    
    # 创建并运行应用
    app = AWTKDemoApp()
    success = app.run()
    
    if success:
        print("程序执行成功")
    else:
        print("程序执行失败")
        sys.exit(1)


if __name__ == "__main__":
    main()