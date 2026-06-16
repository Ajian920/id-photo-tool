# 证件照工作室 Pro

> 🎯 在线智能证件照制作工具 — AI 抠图 + 换背景 + 美颜 + 排版打印

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

## ✨ 功能特性

- 🤖 **AI 智能抠图** — 基于 `@imgly/background-removal` 深度学习模型，浏览器本地运行
- 🎨 **一键换背景** — 10 种预设颜色 + 自定义取色器，实时预览 + 确认流程
- 🖌 **边缘精修** — 羽化柔化 + 边缘扩展/收缩，消除白边
- ✨ **AI 美颜** — 磨皮美肤、美白增亮、瘦脸
- 🎚 **色彩调整** — 亮度 / 对比度 / 饱和度 / 锐化
- 📏 **12 种规格** — 一寸、二寸、护照、签证、身份证等 + 自定义 mm
- 💾 **多格式导出** — 单张 JPG/PNG + 4 种排版打印 (4×2 / 3×2 / 2×2 / 5×3)
- ↩️ **撤销重做** — 30 步历史记录，Ctrl+Z/Y
- ⌨️ **快捷键** — Ctrl+S 下载 · Ctrl+滚轮 缩放 · Ctrl+V 粘贴

## 🚀 快速开始

### Windows 用户

双击 `启动.bat`，自动启动服务器并打开浏览器。

### Mac / Linux 用户

```bash
python3 serve.py
```

然后访问 **http://localhost:8080/index.html**

## 📖 使用教程

1. **上传照片** — 拖拽 / 点击 / Ctrl+V 粘贴
2. **AI 抠图** — 点击「🤖 AI 智能抠图」（首次需下载模型 ~5MB）
3. **换背景** — 从右侧颜色面板选择，预览后确认
4. **美颜调色** — 根据需求调整滑块
5. **选择规格** — 从预设尺寸中选择或自定义
6. **下载导出** — 单张或排版打印

## 🛠 技术栈

- 纯前端，无需后端
- Canvas API 图像处理
- [@imgly/background-removal](https://www.npmjs.com/package/@imgly/background-removal) AI 抠图
- 300 DPI 专业打印分辨率

## 📁 项目结构

```
id-photo-tool/
├── index.html      # 主应用
├── serve.py        # 本地开发服务器
├── 启动.bat         # Windows 一键启动
├── README.md       # 项目文档
└── LICENSE         # MIT 许可证
```

## 📸 界面预览

上传照片后依次完成：抠图 → 换背景 → 美颜 → 下载

## 👤 作者

**Ajian920** — [GitHub](https://github.com/Ajian920)

## 📄 License

MIT © 2025 Ajian920
