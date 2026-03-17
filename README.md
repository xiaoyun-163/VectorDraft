# VectorDraft Pro 🛠️

[![Release](https://img.shields.io/github/v/release/xiaoyun-163/VectorDraft?style=flat-square&color=blue)](https://github.com/xiaoyun-163/VectorDraft/releases/latest)
[![License](https://img.shields.io/github/license/xiaoyun-163/VectorDraft?style=flat-square)](LICENSE)

**VectorDraft Pro** 是一款专为工业 CAD 工作流优化的图像转 DXF 矢量轮廓提取工具。

## 🎯 解决痛点
在工业软件（如 CATIA、AutoCAD）中，直接导入位图往往会产生严重的“双线重影”或碎线。本工具通过底层算法优化，实现了：
- **高精度单轮廓提取**：彻底消除双线，生成的 DXF 路径平滑、闭合。
- **免配置运行**：内置 `potrace` 与 `mkbitmap` 引擎，单文件绿色运行。

## ✨ 技术特性
- **UAC 管理员集成**：内置管理员权限清单，完美绕过 Windows 智能应用控制（SAC）拦截。
- **High-DPI 适配**：集成 256px 多尺寸高清图标，适配 4K/高分屏工业工作站。
- **软件规格化**：封装完整的版本元数据与版权信息，符合工程化交付标准。

## 🚀 快速开始
1. 前往 [Releases](https://github.com/xiaoyun-163/VectorDraft/releases/latest) 页面。
2. 下载 `VectorDraft.exe`。
3. 以管理员身份运行，选择图片并点击转换，DXF 将自动生成在同目录下。

---

## 📄 开源致谢 (Credits)
核心矢量化功能由以下开源项目驱动：
- [Potrace](http://potrace.sourceforge.net/) (GPL License)
- [Mkbitmap](http://potrace.sourceforge.net/mkbitmap.html)

Developed by [xiaoyun-163](https://github.com/xiaoyun-163)
