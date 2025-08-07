# PyCharm中使用AWTK的完整指南

## 1. 环境准备

### 1.1 安装AWTK
```bash
# 运行安装脚本
./install_awtk.sh
```

### 1.2 验证安装
```bash
python3 -c "import awtk; print('AWTK安装成功')"
```

## 2. PyCharm项目配置

### 2.1 打开项目
1. 启动PyCharm
2. 选择"Open"或"Open Directory"
3. 选择`awtk_demo`文件夹

### 2.2 配置Python解释器
1. 打开 `File` → `Settings` (Windows/Linux) 或 `PyCharm` → `Preferences` (macOS)
2. 导航到 `Project: awtk_demo` → `Python Interpreter`
3. 点击齿轮图标 → `Add`
4. 选择 `Existing Environment`
5. 选择Python解释器路径（建议使用虚拟环境）
6. 点击 `OK`

### 2.3 配置运行环境
1. 打开 `Run` → `Edit Configurations`
2. 点击 `+` 号 → `Python`
3. 配置以下参数：
   - **Name**: `AWTK Demo`
   - **Script path**: `$PROJECT_DIR$/main.py`
   - **Working directory**: `$PROJECT_DIR$`
   - **Environment variables**:
     ```
     PYTHONUNBUFFERED=1
     AWTK_ROOT=/usr/local
     LD_LIBRARY_PATH=/usr/local/lib:$LD_LIBRARY_PATH
     ```

## 3. 项目结构

```
awtk_demo/
├── main.py                 # 基础演示程序
├── advanced_demo.py        # 高级功能演示
├── requirements.txt        # 项目依赖
├── install_awtk.sh        # 安装脚本
├── README.md              # 项目说明
├── PYCHARM_GUIDE.md       # PyCharm使用指南
└── .idea/                 # PyCharm配置
    └── runConfigurations/
        └── AWTK_Demo.xml  # 运行配置
```

## 4. 运行程序

### 4.1 基础演示
1. 右键点击 `main.py`
2. 选择 `Run 'main'`
3. 或使用快捷键 `Shift + F10`

### 4.2 高级演示
1. 右键点击 `advanced_demo.py`
2. 选择 `Run 'advanced_demo'`

### 4.3 使用配置的运行配置
1. 点击工具栏的运行配置下拉菜单
2. 选择 `AWTK Demo`
3. 点击运行按钮

## 5. 调试配置

### 5.1 设置断点
1. 在代码行号左侧点击设置断点
2. 使用 `Ctrl + F8` (Windows/Linux) 或 `Cmd + F8` (macOS)

### 5.2 启动调试
1. 右键点击Python文件
2. 选择 `Debug 'filename'`
3. 或使用快捷键 `Shift + F9`

### 5.3 调试窗口
- **Variables**: 查看变量值
- **Watches**: 监视表达式
- **Call Stack**: 调用栈
- **Breakpoints**: 断点管理

## 6. 代码编辑技巧

### 6.1 代码补全
- 输入 `awtk.` 会自动显示可用的类和方法
- 使用 `Ctrl + Space` 触发代码补全

### 6.2 重构
- 重命名变量/函数：`Shift + F6`
- 提取方法：`Ctrl + Alt + M`
- 提取变量：`Ctrl + Alt + V`

### 6.3 代码检查
- 实时错误检查
- 代码风格检查
- 导入优化

## 7. 常见问题解决

### 7.1 找不到awtk模块
**症状**: `ModuleNotFoundError: No module named 'awtk'`

**解决方案**:
1. 检查AWTK是否正确安装
2. 确认Python解释器配置正确
3. 重启PyCharm
4. 检查环境变量设置

### 7.2 运行时错误
**症状**: 程序启动后立即崩溃

**解决方案**:
1. 检查控制台错误信息
2. 确认系统依赖已安装
3. 检查LD_LIBRARY_PATH环境变量
4. 尝试在终端中运行程序

### 7.3 显示问题
**症状**: 窗口显示异常或无法显示

**解决方案**:
1. 检查X11转发设置（远程开发）
2. 确认显示环境变量
3. 检查图形驱动
4. 尝试使用不同的显示后端

## 8. 性能优化

### 8.1 PyCharm设置
1. 增加内存分配：`Help` → `Edit Custom VM Options`
2. 禁用不必要的插件
3. 配置代码检查规则

### 8.2 代码优化
1. 使用事件驱动编程
2. 避免阻塞主线程
3. 合理使用布局管理器
4. 优化资源加载

## 9. 版本控制

### 9.1 Git集成
1. 初始化Git仓库：`VCS` → `Enable Version Control Integration`
2. 提交更改：`Ctrl + K`
3. 推送更改：`Ctrl + Shift + K`

### 9.2 .gitignore配置
```
# PyCharm
.idea/
*.iml

# Python
__pycache__/
*.pyc
*.pyo
*.pyd
.Python
env/
venv/
ENV/

# AWTK
*.so
*.dll
*.dylib
```

## 10. 部署和分发

### 10.1 打包应用
```bash
# 安装PyInstaller
pip install pyinstaller

# 打包应用
pyinstaller --onefile --windowed main.py
```

### 10.2 创建安装包
```bash
# 使用setuptools
python setup.py sdist bdist_wheel
```

## 11. 最佳实践

### 11.1 项目组织
- 使用清晰的目录结构
- 分离UI逻辑和业务逻辑
- 使用配置文件管理设置

### 11.2 代码风格
- 遵循PEP 8规范
- 使用类型注解
- 编写文档字符串
- 进行单元测试

### 11.3 调试技巧
- 使用日志记录
- 添加断言
- 使用调试器
- 性能分析

## 12. 参考资源

- [AWTK官方文档](https://github.com/zlgopen/awtk)
- [PyCharm官方文档](https://www.jetbrains.com/pycharm/)
- [Python官方文档](https://docs.python.org/)
- [AWTK Python绑定](https://github.com/zlgopen/awtk-bindings)

## 13. 联系支持

如果遇到问题：
1. 查看官方文档
2. 搜索GitHub Issues
3. 提交新的Issue
4. 参与社区讨论