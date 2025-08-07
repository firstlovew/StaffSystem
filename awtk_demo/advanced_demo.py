#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AWTK Python 高级功能演示
展示在PyCharm中使用AWTK的高级特性
"""

import sys
import os

try:
    import awtk
except ImportError:
    print("错误：无法导入AWTK模块")
    sys.exit(1)


class AdvancedAWTKDemo:
    """AWTK高级功能演示"""
    
    def __init__(self):
        self.window = None
        self.current_page = 0
        self.pages = []
        
    def create_main_window(self):
        """创建主窗口"""
        self.window = awtk.Window()
        self.window.set_title("AWTK高级功能演示")
        self.window.set_size(900, 700)
        self.window.set_position(50, 50)
        
        # 设置窗口属性
        self.window.set_resizable(True)
        self.window.set_min_size(600, 400)
        
        return True
    
    def create_navigation(self):
        """创建导航栏"""
        # 创建导航按钮容器
        nav_container = awtk.Container(self.window)
        nav_container.set_position(10, 10)
        nav_container.set_size(880, 50)
        
        # 导航按钮
        buttons = [
            ("基础控件", self.show_basic_widgets),
            ("布局管理", self.show_layout_demo),
            ("事件处理", self.show_event_demo),
            ("主题样式", self.show_theme_demo),
            ("动画效果", self.show_animation_demo)
        ]
        
        for i, (text, callback) in enumerate(buttons):
            btn = awtk.Button(nav_container)
            btn.set_text(text)
            btn.set_position(10 + i * 170, 10)
            btn.set_size(160, 30)
            btn.on_click = callback
    
    def show_basic_widgets(self, event=None):
        """显示基础控件演示"""
        self.clear_content()
        
        content = awtk.Container(self.window)
        content.set_position(10, 70)
        content.set_size(880, 620)
        
        # 标签
        label = awtk.Label(content)
        label.set_text("基础控件演示")
        label.set_position(10, 10)
        label.set_size(200, 30)
        label.set_font_size(16)
        
        # 文本框
        text_entry = awtk.Entry(content)
        text_entry.set_text("请输入文本")
        text_entry.set_position(10, 50)
        text_entry.set_size(200, 30)
        
        # 多行文本框
        text_area = awtk.TextArea(content)
        text_area.set_text("这是一个多行文本框\n可以输入多行文本")
        text_area.set_position(10, 100)
        text_area.set_size(300, 100)
        
        # 复选框
        checkbox = awtk.CheckBox(content)
        checkbox.set_text("同意条款")
        checkbox.set_position(10, 220)
        checkbox.set_size(150, 30)
        
        # 单选按钮
        radio1 = awtk.RadioButton(content)
        radio1.set_text("选项1")
        radio1.set_position(10, 260)
        radio1.set_size(100, 30)
        
        radio2 = awtk.RadioButton(content)
        radio2.set_text("选项2")
        radio2.set_position(120, 260)
        radio2.set_size(100, 30)
        
        # 下拉框
        combo = awtk.ComboBox(content)
        combo.add_item("选项A")
        combo.add_item("选项B")
        combo.add_item("选项C")
        combo.set_position(10, 300)
        combo.set_size(150, 30)
        
        # 进度条
        progress = awtk.ProgressBar(content)
        progress.set_position(10, 350)
        progress.set_size(200, 20)
        progress.set_value(60)
        
        # 滑块
        slider = awtk.Slider(content)
        slider.set_position(10, 390)
        slider.set_size(200, 30)
        slider.set_value(50)
        
        self.pages.append(content)
    
    def show_layout_demo(self, event=None):
        """显示布局管理演示"""
        self.clear_content()
        
        content = awtk.Container(self.window)
        content.set_position(10, 70)
        content.set_size(880, 620)
        
        # 标题
        title = awtk.Label(content)
        title.set_text("布局管理演示")
        title.set_position(10, 10)
        title.set_size(200, 30)
        title.set_font_size(16)
        
        # 网格布局示例
        grid_label = awtk.Label(content)
        grid_label.set_text("网格布局：")
        grid_label.set_position(10, 50)
        grid_label.set_size(100, 20)
        
        # 创建网格容器
        grid = awtk.GridLayout()
        grid.set_position(10, 80)
        grid.set_size(400, 200)
        
        # 添加网格项
        for i in range(3):
            for j in range(3):
                btn = awtk.Button(grid)
                btn.set_text(f"({i},{j})")
                grid.add_widget(btn, i, j)
        
        # 垂直布局示例
        vbox_label = awtk.Label(content)
        vbox_label.set_text("垂直布局：")
        vbox_label.set_position(450, 50)
        vbox_label.set_size(100, 20)
        
        vbox = awtk.VBoxLayout()
        vbox.set_position(450, 80)
        vbox.set_size(200, 200)
        
        for i in range(4):
            btn = awtk.Button(vbox)
            btn.set_text(f"按钮{i+1}")
            vbox.add_widget(btn)
        
        # 水平布局示例
        hbox_label = awtk.Label(content)
        hbox_label.set_text("水平布局：")
        hbox_label.set_position(10, 300)
        hbox_label.set_size(100, 20)
        
        hbox = awtk.HBoxLayout()
        hbox.set_position(10, 330)
        hbox.set_size(400, 50)
        
        for i in range(4):
            btn = awtk.Button(hbox)
            btn.set_text(f"Btn{i+1}")
            hbox.add_widget(btn)
        
        self.pages.append(content)
    
    def show_event_demo(self, event=None):
        """显示事件处理演示"""
        self.clear_content()
        
        content = awtk.Container(self.window)
        content.set_position(10, 70)
        content.set_size(880, 620)
        
        # 标题
        title = awtk.Label(content)
        title.set_text("事件处理演示")
        title.set_position(10, 10)
        title.set_size(200, 30)
        title.set_font_size(16)
        
        # 事件日志显示区域
        log_label = awtk.Label(content)
        log_label.set_text("事件日志：")
        log_label.set_position(10, 50)
        log_label.set_size(100, 20)
        
        self.log_area = awtk.TextArea(content)
        self.log_area.set_position(10, 80)
        self.log_area.set_size(400, 200)
        self.log_area.set_readonly(True)
        
        # 测试按钮
        test_btn = awtk.Button(content)
        test_btn.set_text("测试点击事件")
        test_btn.set_position(450, 80)
        test_btn.set_size(150, 40)
        test_btn.on_click = self.on_test_click
        
        # 鼠标事件测试
        mouse_btn = awtk.Button(content)
        mouse_btn.set_text("鼠标事件测试")
        mouse_btn.set_position(450, 140)
        mouse_btn.set_size(150, 40)
        mouse_btn.on_mouse_down = self.on_mouse_down
        mouse_btn.on_mouse_up = self.on_mouse_up
        mouse_btn.on_mouse_move = self.on_mouse_move
        
        # 键盘事件测试
        key_entry = awtk.Entry(content)
        key_entry.set_text("键盘事件测试")
        key_entry.set_position(450, 200)
        key_entry.set_size(200, 30)
        key_entry.on_key_down = self.on_key_down
        
        self.pages.append(content)
    
    def show_theme_demo(self, event=None):
        """显示主题样式演示"""
        self.clear_content()
        
        content = awtk.Container(self.window)
        content.set_position(10, 70)
        content.set_size(880, 620)
        
        # 标题
        title = awtk.Label(content)
        title.set_text("主题样式演示")
        title.set_position(10, 10)
        title.set_size(200, 30)
        title.set_font_size(16)
        
        # 样式按钮
        style_buttons = [
            ("默认样式", "default"),
            ("主要按钮", "primary"),
            ("成功按钮", "success"),
            ("警告按钮", "warning"),
            ("危险按钮", "danger")
        ]
        
        for i, (text, style) in enumerate(style_buttons):
            btn = awtk.Button(content)
            btn.set_text(text)
            btn.set_position(10 + (i % 3) * 200, 60 + (i // 3) * 60)
            btn.set_size(180, 40)
            btn.set_style(style)
        
        self.pages.append(content)
    
    def show_animation_demo(self, event=None):
        """显示动画效果演示"""
        self.clear_content()
        
        content = awtk.Container(self.window)
        content.set_position(10, 70)
        content.set_size(880, 620)
        
        # 标题
        title = awtk.Label(content)
        title.set_text("动画效果演示")
        title.set_position(10, 10)
        title.set_size(200, 30)
        title.set_font_size(16)
        
        # 动画按钮
        anim_btn = awtk.Button(content)
        anim_btn.set_text("点击查看动画")
        anim_btn.set_position(10, 60)
        anim_btn.set_size(150, 40)
        anim_btn.on_click = self.on_animation_click
        
        # 动画对象
        self.anim_label = awtk.Label(content)
        self.anim_label.set_text("动画文本")
        self.anim_label.set_position(200, 60)
        self.anim_label.set_size(100, 30)
        
        self.pages.append(content)
    
    def clear_content(self):
        """清除当前内容"""
        for page in self.pages:
            page.destroy()
        self.pages.clear()
    
    def on_test_click(self, event):
        """测试点击事件"""
        self.log_area.append_text("按钮点击事件触发\n")
    
    def on_mouse_down(self, event):
        """鼠标按下事件"""
        self.log_area.append_text(f"鼠标按下：{event.x}, {event.y}\n")
    
    def on_mouse_up(self, event):
        """鼠标释放事件"""
        self.log_area.append_text(f"鼠标释放：{event.x}, {event.y}\n")
    
    def on_mouse_move(self, event):
        """鼠标移动事件"""
        self.log_area.append_text(f"鼠标移动：{event.x}, {event.y}\n")
    
    def on_key_down(self, event):
        """键盘按下事件"""
        self.log_area.append_text(f"按键：{event.key}\n")
    
    def on_animation_click(self, event):
        """动画按钮点击"""
        # 简单的位移动画
        import time
        import threading
        
        def animate():
            for i in range(100):
                self.anim_label.set_position(200 + i, 60 + i)
                time.sleep(0.05)
            for i in range(100):
                self.anim_label.set_position(300 - i, 160 - i)
                time.sleep(0.05)
        
        thread = threading.Thread(target=animate)
        thread.start()
    
    def run(self):
        """运行应用程序"""
        try:
            print("启动AWTK高级功能演示...")
            
            # 创建主窗口
            if not self.create_main_window():
                return False
            
            # 创建导航
            self.create_navigation()
            
            # 显示默认页面
            self.show_basic_widgets()
            
            # 显示窗口
            self.window.show()
            print("高级演示窗口已显示")
            
            # 运行事件循环
            awtk.run()
            
            print("高级演示程序正常退出")
            return True
            
        except Exception as e:
            print(f"高级演示程序运行出错：{e}")
            return False


def main():
    """主函数"""
    print("=" * 50)
    print("AWTK Python 高级功能演示")
    print("=" * 50)
    
    # 创建并运行应用
    app = AdvancedAWTKDemo()
    success = app.run()
    
    if success:
        print("高级演示程序执行成功")
    else:
        print("高级演示程序执行失败")
        sys.exit(1)


if __name__ == "__main__":
    main()