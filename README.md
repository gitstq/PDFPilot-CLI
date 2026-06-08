<p align="center">
  <img src="https://img.shields.io/badge/version-v1.0.0-blue.svg" alt="Version" />
  <img src="https://img.shields.io/badge/python-3.8%2B-green.svg" alt="Python" />
  <img src="https://img.shields.io/badge/license-MIT-orange.svg" alt="License" />
  <img src="https://img.shields.io/badge/pypdf-powered-purple.svg" alt="pypdf" />
</p>

<p align="center">
  <b>简体中文</b> | <a href="#繁體中文">繁體中文</a> | <a href="#english">English</a>
</p>

---

# 🛩️ PDFPilot-CLI

> **轻量级终端 PDF 智能处理引擎** —— 一条命令，搞定 PDF 全部操作。

---

## 🎉 项目介绍

还在为处理 PDF 发愁吗？装个几百 MB 的软件、忍受龟速的在线转换、担心文件隐私泄露……这些痛点，PDFPilot-CLI 统统帮你解决。

**PDFPilot-CLI** 是一款专为开发者、运维人员和效率爱好者打造的 **终端 PDF 处理工具**。它基于 Python 生态，以极简的命令行交互方式，提供 **15 项核心功能**，覆盖 PDF 处理的日常场景——从合并拆分、压缩加密，到水印页码、文本提取，一应俱全。

### 🎯 核心价值

- **轻如羽毛**：零 GUI 依赖，纯命令行运行，资源占用极低
- **快如闪电**：毫秒级响应，批量处理不在话下
- **稳如磐石**：基于成熟的 pypdf 库，兼容性强，处理可靠
- **简如呼吸**：一条命令搞定一切，告别复杂参数和繁琐配置

### 🔥 差异化亮点

| 特性 | PDFPilot-CLI | 传统 GUI 工具 | 在线转换服务 |
|------|:---:|:---:|:---:|
| 安装体积 | **~1MB** | 100-500MB | 无需安装 |
| 隐私安全 | **本地处理** | 本地处理 | 上传至服务器 |
| 批量处理 | **原生支持** | 部分支持 | 通常不支持 |
| 自动化集成 | **完美支持** | 几乎不支持 | 不支持 |
| 跨平台 | **全平台** | 部分平台 | 全平台 |
| 费用 | **完全免费** | 部分收费 | 限制功能 |

---

## ✨ 核心特性

- 🔄 **PDF 合并** —— 将多个 PDF 文件无缝拼接为一个文档，支持自定义排序
- ✂️ **PDF 拆分** —— 按页码范围精准拆分，想拆哪页拆哪页
- 📦 **智能压缩** —— 三档压缩质量（低/中/高），在文件体积和画质之间找到最佳平衡
- 💧 **文字水印** —— 自定义水印内容、字号、透明度，保护你的文档版权
- 🔢 **页码添加** —— 一键为 PDF 添加页码，支持多种位置和格式
- 📋 **元数据查看** —— 快速查看 PDF 的标题、作者、页数等详细信息
- ✏️ **元数据编辑** —— 自由设置 PDF 的标题、作者、主题等元信息
- 🔒 **PDF 加密** —— 为 PDF 添加密码保护，守护文档安全
- 🔓 **PDF 解密** —— 移除 PDF 密码限制，恢复自由访问
- 📝 **文本提取** —— 将 PDF 中的文本内容提取为纯文本，方便二次编辑
- 🔄 **页面旋转** —— 批量旋转 PDF 页面方向，支持 90°/180°/270°
- 📑 **页面提取** —— 从 PDF 中提取指定页面，生成新文档
- ⚡ **批量压缩** —— 一键批量压缩文件夹中的所有 PDF 文件
- 🌊 **批量水印** —— 一键为文件夹中的所有 PDF 添加统一水印
- ✅ **文件验证** —— 检验 PDF 文件完整性，快速定位损坏文件

---

## 🚀 快速开始

### 环境要求

- **Python** 3.8 或更高版本
- **pip** 包管理器

### 安装

```bash
# 使用 pip 安装（推荐）
pip install pdfpilot-cli

# 升级到最新版本
pip install --upgrade pdfpilot-cli
```

### 验证安装

```bash
pdfpilot --version
```

看到版本号输出即表示安装成功，开始你的 PDF 处理之旅吧！

---

## 📖 详细使用指南

### 1. 🔄 合并 PDF（merge）

将多个 PDF 文件合并为一个文档：

```bash
# 合并指定文件
pdfpilot merge input1.pdf input2.pdf input3.pdf -o merged.pdf

# 合并当前目录下所有 PDF
pdfpilot merge *.pdf -o all-in-one.pdf
```

### 2. ✂️ 拆分 PDF（split）

按页码范围拆分 PDF：

```bash
# 提取第 1-5 页
pdfpilot split document.pdf -p 1-5 -o part1.pdf

# 提取第 6 页到最后一页
pdfpilot split document.pdf -p 6-end -o part2.pdf

# 提取第 1、3、5 页
pdfpilot split document.pdf -p 1,3,5 -o selected.pdf
```

### 3. 📦 压缩 PDF（compress）

三档压缩质量，按需选择：

```bash
# 低质量压缩（体积最小，适合归档）
pdfpilot compress input.pdf -o compressed.pdf -q low

# 中等质量压缩（推荐日常使用）
pdfpilot compress input.pdf -o compressed.pdf -q medium

# 高质量压缩（画质优先）
pdfpilot compress input.pdf -o compressed.pdf -q high
```

### 4. 💧 添加水印（watermark）

为 PDF 添加自定义文字水印：

```bash
# 添加"机密"水印
pdfpilot watermark input.pdf -o watermarked.pdf -t "机密" -s 50 -o 0.3

# 添加斜对角水印
pdfpilot watermark input.pdf -o watermarked.pdf -t "DRAFT" -a 45
```

### 5. 🔢 添加页码（number）

为 PDF 页面添加页码：

```bash
# 在页面底部居中添加页码
pdfpilot number input.pdf -o numbered.pdf

# 自定义页码格式
pdfpilot number input.pdf -o numbered.pdf -f "第 %d 页"
```

### 6. 📋 查看元数据（info）

快速查看 PDF 文件信息：

```bash
# 查看文件详情
pdfpilot info document.pdf
```

输出示例：
```
📄 文件信息：document.pdf
   标题：项目报告
   作者：张三
   页数：42
   创建时间：2025-01-15
   文件大小：2.3 MB
```

### 7. ✏️ 设置元数据（meta）

编辑 PDF 的元数据信息：

```bash
# 设置标题和作者
pdfpilot meta document.pdf -t "年度报告" -a "李四"

# 设置完整元信息
pdfpilot meta document.pdf --title "年度报告" --author "李四" --subject "财务数据" --keywords "2025,财务"
```

### 8. 🔒 加密 PDF（encrypt）

为 PDF 文件添加密码保护：

```bash
# 使用密码加密
pdfpilot encrypt input.pdf -o encrypted.pdf -p "your_password"
```

### 9. 🔓 解密 PDF（decrypt）

移除 PDF 文件的密码保护：

```bash
# 解密 PDF 文件
pdfpilot decrypt encrypted.pdf -o decrypted.pdf -p "your_password"
```

### 10. 📝 提取文本（extract-text）

提取 PDF 中的文本内容：

```bash
# 提取全部文本
pdfpilot extract-text document.pdf -o output.txt

# 提取指定页面的文本
pdfpilot extract-text document.pdf -p 1-5 -o output.txt
```

### 11. 🔄 旋转页面（rotate）

旋转 PDF 页面方向：

```bash
# 顺时针旋转 90 度
pdfpilot rotate input.pdf -o rotated.pdf -d 90

# 逆时针旋转 90 度
pdfpilot rotate input.pdf -o rotated.pdf -d 270

# 旋转 180 度
pdfpilot rotate input.pdf -o rotated.pdf -d 180
```

### 12. 📑 提取页面（extract-pages）

从 PDF 中提取指定页面生成新文件：

```bash
# 提取第 1、3、5、7 页
pdfpilot extract-pages document.pdf -p 1,3,5,7 -o extracted.pdf

# 提取第 10-20 页
pdfpilot extract-pages document.pdf -p 10-20 -o chapter2.pdf
```

### 13. ⚡ 批量压缩（batch-compress）

一键批量压缩文件夹中的所有 PDF：

```bash
# 批量压缩（中等质量）
pdfpilot batch-compress ./pdfs/ -q medium

# 批量压缩到指定输出目录
pdfpilot batch-compress ./pdfs/ -o ./compressed/ -q low
```

### 14. 🌊 批量水印（batch-watermark）

为文件夹中的所有 PDF 统一添加水印：

```bash
# 批量添加水印
pdfpilot batch-watermark ./pdfs/ -t "内部文件" -s 40

# 批量添加斜角水印
pdfpilot batch-watermark ./pdfs/ -t "CONFIDENTIAL" -a 30 -o 0.2
```

### 15. ✅ 验证文件（validate）

检验 PDF 文件是否完整有效：

```bash
# 验证单个文件
pdfpilot validate document.pdf

# 验证多个文件
pdfpilot validate file1.pdf file2.pdf file3.pdf
```

输出示例：
```
✅ document.pdf - 文件有效
❌ corrupted.pdf - 文件已损坏：第 3 页数据缺失
✅ report.pdf - 文件有效
```

---

## 💡 设计思路与迭代规划

### 🏗️ 设计哲学

PDFPilot-CLI 的设计遵循以下核心原则：

1. **Unix 哲学**：一个工具做好一件事，通过管道和组合实现复杂操作
2. **渐进式复杂度**：默认参数开箱即用，高级选项按需暴露
3. **友好错误处理**：清晰的错误提示，帮助用户快速定位和解决问题
4. **零外部依赖**：核心功能仅依赖 pypdf，安装快速、运行稳定

### 🗺️ 迭代规划

#### v1.0.0（当前版本）—— 基础能力完备
- ✅ 15 项核心 PDF 处理功能
- ✅ 完善的命令行参数解析
- ✅ 友好的错误提示和帮助信息

#### v1.1.0 —— 体验优化
- 🔄 进度条显示（大批量处理时）
- 🔄 输出目录自动创建
- 🔄 更丰富的压缩质量档位

#### v1.2.0 —— 能力扩展
- 📋 PDF 转图片功能
- 🖼️ 图片转 PDF 功能
- 📊 PDF 页面重排序

#### v2.0.0 —— 架构升级
- ⚡ 多线程/异步处理引擎
- 🔌 插件系统（支持自定义扩展）
- 🌐 多语言输出支持

---

## 📦 安装与打包指南

### 从源码安装

```bash
# 克隆仓库
git clone https://github.com/gitstq/PDFPilot-CLI.git
cd PDFPilot-CLI

# 安装到本地环境
pip install -e .

# 或直接安装
pip install .
```

### 构建分发包

```bash
# 安装构建工具
pip install build

# 构建 wheel 和 sdist
python -m build
```

构建产物位于 `dist/` 目录下，可直接分发给其他用户安装。

### Docker 部署

```bash
# 拉取镜像
docker pull ghcr.io/gitstq/pdfpilot-cli:latest

# 使用容器处理 PDF
docker run -v /path/to/pdfs:/data pdfpilot-cli merge /data/a.pdf /data/b.pdf -o /data/merged.pdf
```

---

## 🤝 贡献指南

我们欢迎并感谢每一位贡献者！无论你是修复了一个 Bug、添加了一个新功能，还是改进了文档，每一份贡献都让 PDFPilot-CLI 变得更好。

### 参与贡献的步骤

1. **Fork** 本仓库
2. 创建特性分支：`git checkout -b feature/your-feature-name`
3. 提交你的改动：`git commit -m 'feat: add your feature description'`
4. 推送到远程分支：`git push origin feature/your-feature-name`
5. 提交 **Pull Request**

### 提交规范

请遵循 [Conventional Commits](https://www.conventionalcommits.org/) 规范：

- `feat:` 新功能
- `fix:` Bug 修复
- `docs:` 文档更新
- `refactor:` 代码重构
- `test:` 测试相关
- `chore:` 构建/工具链相关

### 代码风格

- 遵循 PEP 8 编码规范
- 使用 **Black** 进行代码格式化
- 使用 **isort** 整理 import 语句
- 编写清晰的函数文档字符串

---

## 📄 开源协议

本项目基于 [MIT License](https://opensource.org/licenses/MIT) 开源。

```
MIT License

Copyright (c) 2025 PDFPilot-CLI Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

简而言之：你可以自由使用、修改、分发本软件，唯一的要求是保留版权声明和许可声明。

---

## 📬 联系方式

- 🐛 问题反馈：[提交 Issue](https://github.com/gitstq/PDFPilot-CLI/issues)
- 💡 功能建议：[发起 Discussion](https://github.com/gitstq/PDFPilot-CLI/discussions)
- 📧 邮件联系：通过 GitHub Profile 获取联系方式

---

<p align="center">
  如果你觉得 PDFPilot-CLI 对你有帮助，请给项目一个 ⭐ Star！<br/>
  你的支持是我们持续迭代的动力 💪
</p>

---
---

<a id="繁體中文"></a>

<p align="center">
  <a href="#top">简体中文</a> | <b>繁體中文</b> | <a href="#english">English</a>
</p>

---

# 🛩️ PDFPilot-CLI

> **輕量級終端 PDF 智慧處理引擎** —— 一條命令，搞定 PDF 全部操作。

---

## 🎉 專案介紹

還在為處理 PDF 發愁嗎？裝個幾百 MB 的軟體、忍受龜速的線上轉換、擔心檔案隱私洩露……這些痛點，PDFPilot-CLI 統統幫你解決。

**PDFPilot-CLI** 是一款專為開發者、運維人員和效率愛好者打造的 **終端 PDF 處理工具**。它基於 Python 生態，以極簡的命令列互動方式，提供 **15 項核心功能**，覆蓋 PDF 處理的日常場景——從合併拆分、壓縮加密，到浮水印頁碼、文字提取，一應俱全。

### 🎯 核心價值

- **輕如羽毛**：零 GUI 依賴，純命令列運行，資源佔用極低
- **快如閃電**：毫秒級回應，批次處理不在話下
- **穩如磐石**：基於成熟的 pypdf 函式庫，相容性強，處理可靠
- **簡如呼吸**：一條命令搞定一切，告別複雜參數和繁瑣配置

### 🔥 差異化亮點

| 特性 | PDFPilot-CLI | 傳統 GUI 工具 | 線上轉換服務 |
|------|:---:|:---:|:---:|
| 安裝體積 | **~1MB** | 100-500MB | 無需安裝 |
| 隱私安全 | **本地處理** | 本地處理 | 上傳至伺服器 |
| 批次處理 | **原生支援** | 部分支援 | 通常不支援 |
| 自動化整合 | **完美支援** | 幾乎不支援 | 不支援 |
| 跨平台 | **全平台** | 部分平台 | 全平台 |
| 費用 | **完全免費** | 部分收費 | 限制功能 |

---

## ✨ 核心特性

- 🔄 **PDF 合併** —— 將多個 PDF 檔案無縫拼接為一個文檔，支援自訂排序
- ✂️ **PDF 拆分** —— 按頁碼範圍精準拆分，想拆哪頁拆哪頁
- 📦 **智慧壓縮** —— 三檔壓縮品質（低/中/高），在檔案體積和畫質之間找到最佳平衡
- 💧 **文字浮水印** —— 自訂浮水印內容、字號、透明度，保護你的文檔版權
- 🔢 **頁碼添加** —— 一鍵為 PDF 添加頁碼，支援多種位置和格式
- 📋 **Metadata 檢視** —— 快速檢視 PDF 的標題、作者、頁數等詳細資訊
- ✏️ **Metadata 編輯** —— 自由設定 PDF 的標題、作者、主題等 Meta 資訊
- 🔒 **PDF 加密** —— 為 PDF 添加密碼保護，守護文檔安全
- 🔓 **PDF 解密** —— 移除 PDF 密碼限制，恢復自由存取
- 📝 **文字提取** —— 將 PDF 中的文字內容提取為純文字，方便二次編輯
- 🔄 **頁面旋轉** —— 批次旋轉 PDF 頁面方向，支援 90°/180°/270°
- 📑 **頁面提取** —— 從 PDF 中提取指定頁面，生成新文檔
- ⚡ **批次壓縮** —— 一鍵批次壓縮資料夾中的所有 PDF 檔案
- 🌊 **批次浮水印** —— 一鍵為資料夾中的所有 PDF 添加統一浮水印
- ✅ **檔案驗證** —— 檢驗 PDF 檔案完整性，快速定位損壞檔案

---

## 🚀 快速開始

### 環境要求

- **Python** 3.8 或更高版本
- **pip** 套件管理器

### 安裝

```bash
# 使用 pip 安裝（推薦）
pip install pdfpilot-cli

# 升級到最新版本
pip install --upgrade pdfpilot-cli
```

### 驗證安裝

```bash
pdfpilot --version
```

看到版本號輸出即表示安裝成功，開始你的 PDF 處理之旅吧！

---

## 📖 詳細使用指南

### 1. 🔄 合併 PDF（merge）

將多個 PDF 檔案合併為一個文檔：

```bash
# 合併指定檔案
pdfpilot merge input1.pdf input2.pdf input3.pdf -o merged.pdf

# 合併當前目錄下所有 PDF
pdfpilot merge *.pdf -o all-in-one.pdf
```

### 2. ✂️ 拆分 PDF（split）

按頁碼範圍拆分 PDF：

```bash
# 提取第 1-5 頁
pdfpilot split document.pdf -p 1-5 -o part1.pdf

# 提取第 6 頁到最後一頁
pdfpilot split document.pdf -p 6-end -o part2.pdf

# 提取第 1、3、5 頁
pdfpilot split document.pdf -p 1,3,5 -o selected.pdf
```

### 3. 📦 壓縮 PDF（compress）

三檔壓縮品質，按需選擇：

```bash
# 低品質壓縮（體積最小，適合歸檔）
pdfpilot compress input.pdf -o compressed.pdf -q low

# 中等品質壓縮（推薦日常使用）
pdfpilot compress input.pdf -o compressed.pdf -q medium

# 高品質壓縮（畫質優先）
pdfpilot compress input.pdf -o compressed.pdf -q high
```

### 4. 💧 添加浮水印（watermark）

為 PDF 添加自訂文字浮水印：

```bash
# 添加「機密」浮水印
pdfpilot watermark input.pdf -o watermarked.pdf -t "機密" -s 50 -o 0.3

# 添加斜對角浮水印
pdfpilot watermark input.pdf -o watermarked.pdf -t "DRAFT" -a 45
```

### 5. 🔢 添加頁碼（number）

為 PDF 頁面添加頁碼：

```bash
# 在頁面底部居中添加頁碼
pdfpilot number input.pdf -o numbered.pdf

# 自訂頁碼格式
pdfpilot number input.pdf -o numbered.pdf -f "第 %d 頁"
```

### 6. 📋 檢視 Metadata（info）

快速檢視 PDF 檔案資訊：

```bash
# 檢視檔案詳情
pdfpilot info document.pdf
```

輸出示例：
```
📄 檔案資訊：document.pdf
   標題：專案報告
   作者：張三
   頁數：42
   建立時間：2025-01-15
   檔案大小：2.3 MB
```

### 7. ✏️ 設定 Metadata（meta）

編輯 PDF 的 Metadata 資訊：

```bash
# 設定標題和作者
pdfpilot meta document.pdf -t "年度報告" -a "李四"

# 設定完整 Meta 資訊
pdfpilot meta document.pdf --title "年度報告" --author "李四" --subject "財務資料" --keywords "2025,財務"
```

### 8. 🔒 加密 PDF（encrypt）

為 PDF 檔案添加密碼保護：

```bash
# 使用密碼加密
pdfpilot encrypt input.pdf -o encrypted.pdf -p "your_password"
```

### 9. 🔓 解密 PDF（decrypt）

移除 PDF 檔案的密碼保護：

```bash
# 解密 PDF 檔案
pdfpilot decrypt encrypted.pdf -o decrypted.pdf -p "your_password"
```

### 10. 📝 提取文字（extract-text）

提取 PDF 中的文字內容：

```bash
# 提取全部文字
pdfpilot extract-text document.pdf -o output.txt

# 提取指定頁面的文字
pdfpilot extract-text document.pdf -p 1-5 -o output.txt
```

### 11. 🔄 旋轉頁面（rotate）

旋轉 PDF 頁面方向：

```bash
# 順時針旋轉 90 度
pdfpilot rotate input.pdf -o rotated.pdf -d 90

# 逆時針旋轉 90 度
pdfpilot rotate input.pdf -o rotated.pdf -d 270

# 旋轉 180 度
pdfpilot rotate input.pdf -o rotated.pdf -d 180
```

### 12. 📑 提取頁面（extract-pages）

從 PDF 中提取指定頁面生成新檔案：

```bash
# 提取第 1、3、5、7 頁
pdfpilot extract-pages document.pdf -p 1,3,5,7 -o extracted.pdf

# 提取第 10-20 頁
pdfpilot extract-pages document.pdf -p 10-20 -o chapter2.pdf
```

### 13. ⚡ 批次壓縮（batch-compress）

一鍵批次壓縮資料夾中的所有 PDF：

```bash
# 批次壓縮（中等品質）
pdfpilot batch-compress ./pdfs/ -q medium

# 批次壓縮到指定輸出目錄
pdfpilot batch-compress ./pdfs/ -o ./compressed/ -q low
```

### 14. 🌊 批次浮水印（batch-watermark）

為資料夾中的所有 PDF 統一添加浮水印：

```bash
# 批次添加浮水印
pdfpilot batch-watermark ./pdfs/ -t "內部檔案" -s 40

# 批次添加斜角浮水印
pdfpilot batch-watermark ./pdfs/ -t "CONFIDENTIAL" -a 30 -o 0.2
```

### 15. ✅ 驗證檔案（validate）

檢驗 PDF 檔案是否完整有效：

```bash
# 驗證單一檔案
pdfpilot validate document.pdf

# 驗證多個檔案
pdfpilot validate file1.pdf file2.pdf file3.pdf
```

輸出示例：
```
✅ document.pdf - 檔案有效
❌ corrupted.pdf - 檔案已損壞：第 3 頁資料缺失
✅ report.pdf - 檔案有效
```

---

## 💡 設計思路與迭代規劃

### 🏗️ 設計哲學

PDFPilot-CLI 的設計遵循以下核心原則：

1. **Unix 哲學**：一個工具做好一件事，透過管道和組合實現複雜操作
2. **漸進式複雜度**：預設參數開箱即用，進階選項按需暴露
3. **友善錯誤處理**：清晰的錯誤提示，幫助使用者快速定位和解決問題
4. **零外部依賴**：核心功能僅依賴 pypdf，安裝快速、運行穩定

### 🗺️ 迭代規劃

#### v1.0.0（目前版本）—— 基礎能力完備
- ✅ 15 項核心 PDF 處理功能
- ✅ 完善的命令列參數解析
- ✅ 友善的錯誤提示和說明資訊

#### v1.1.0 —— 體驗優化
- 🔄 進度條顯示（大批次處理時）
- 🔄 輸出目錄自動建立
- 🔄 更豐富的壓縮品質檔位

#### v1.2.0 —— 能力擴展
- 📋 PDF 轉圖片功能
- 🖼️ 圖片轉 PDF 功能
- 📊 PDF 頁面重排序

#### v2.0.0 —— 架構升級
- ⚡ 多執行緒/非同步處理引擎
- 🔌 外掛系統（支援自訂擴展）
- 🌐 多語言輸出支援

---

## 📦 安裝與打包指南

### 從原始碼安裝

```bash
# 克隆倉庫
git clone https://github.com/gitstq/PDFPilot-CLI.git
cd PDFPilot-CLI

# 安裝到本地環境
pip install -e .

# 或直接安裝
pip install .
```

### 建構分發套件

```bash
# 安裝建構工具
pip install build

# 建構 wheel 和 sdist
python -m build
```

建構產物位於 `dist/` 目錄下，可直接分發給其他使用者安裝。

### Docker 部署

```bash
# 拉取映像檔
docker pull ghcr.io/gitstq/pdfpilot-cli:latest

# 使用容器處理 PDF
docker run -v /path/to/pdfs:/data pdfpilot-cli merge /data/a.pdf /data/b.pdf -o /data/merged.pdf
```

---

## 🤝 貢獻指南

我們歡迎並感謝每一位貢獻者！無論你是修復了一個 Bug、添加了一個新功能，還是改進了文件，每一份貢獻都讓 PDFPilot-CLI 變得更好。

### 參與貢獻的步驟

1. **Fork** 本倉庫
2. 建立特性分支：`git checkout -b feature/your-feature-name`
3. 提交你的改動：`git commit -m 'feat: add your feature description'`
4. 推送到遠端分支：`git push origin feature/your-feature-name`
5. 提交 **Pull Request**

### 提交規範

請遵循 [Conventional Commits](https://www.conventionalcommits.org/) 規範：

- `feat:` 新功能
- `fix:` Bug 修復
- `docs:` 文件更新
- `refactor:` 程式碼重構
- `test:` 測試相關
- `chore:` 建構/工具鏈相關

### 程式碼風格

- 遵循 PEP 8 編碼規範
- 使用 **Black** 進行程式碼格式化
- 使用 **isort** 整理 import 語句
- 撰寫清晰的函式文件字串

---

## 📄 開源協議

本專案基於 [MIT License](https://opensource.org/licenses/MIT) 開源。

```
MIT License

Copyright (c) 2025 PDFPilot-CLI Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

簡而言之：你可以自由使用、修改、分發本軟體，唯一的要求是保留版權聲明和許可聲明。

---

## 📬 聯絡方式

- 🐛 問題回饋：[提交 Issue](https://github.com/gitstq/PDFPilot-CLI/issues)
- 💡 功能建議：[發起 Discussion](https://github.com/gitstq/PDFPilot-CLI/discussions)
- 📧 郵件聯繫：透過 GitHub Profile 取得聯絡方式

---

<p align="center">
  如果你觉得 PDFPilot-CLI 對你有幫助，請給專案一個 ⭐ Star！<br/>
  你的支持是我們持續迭代的動力 💪
</p>

---
---

<a id="english"></a>

<p align="center">
  <a href="#top">简体中文</a> | <a href="#繁體中文">繁體中文</a> | <b>English</b>
</p>

---

# 🛩️ PDFPilot-CLI

> **A Lightweight Terminal PDF Intelligent Processing Engine** — One command to rule them all.

---

## 🎉 About the Project

Still struggling with PDF processing? Installing bloated desktop software, enduring sluggish online converters, worrying about privacy leaks... PDFPilot-CLI puts an end to all of that.

**PDFPilot-CLI** is a **terminal-based PDF processing tool** built for developers, sysadmins, and productivity enthusiasts. Powered by the Python ecosystem, it provides **15 core features** through a minimalist command-line interface, covering everyday PDF tasks — from merging and splitting, compression and encryption, to watermarks, page numbering, and text extraction.

### 🎯 Core Values

- **Featherlight**: Zero GUI dependencies, runs entirely in the terminal, minimal resource usage
- **Lightning Fast**: Millisecond-level response times, batch processing is a breeze
- **Rock Solid**: Built on the battle-tested pypdf library — broad compatibility, reliable processing
- **Dead Simple**: One command gets it done — no complex parameters, no tedious configuration

### 🔥 What Sets Us Apart

| Feature | PDFPilot-CLI | Traditional GUI Tools | Online Converters |
|---------|:---:|:---:|:---:|
| Install Size | **~1MB** | 100-500MB | No install needed |
| Privacy | **Local Processing** | Local processing | Uploads to server |
| Batch Processing | **Native Support** | Partial support | Usually unsupported |
| Automation | **Full Support** | Barely supported | Not supported |
| Cross-Platform | **All Platforms** | Partial | All platforms |
| Cost | **Completely Free** | Some paid | Feature-limited |

---

## ✨ Key Features

- 🔄 **PDF Merge** — Seamlessly combine multiple PDF files into one document with custom ordering
- ✂️ **PDF Split** — Precisely split PDFs by page range — extract exactly the pages you need
- 📦 **Smart Compression** — Three quality tiers (low/medium/high) to balance file size and visual quality
- 💧 **Text Watermark** — Customizable watermark text, font size, and opacity to protect your documents
- 🔢 **Page Numbering** — Add page numbers in one click, with multiple position and format options
- 📋 **Metadata Viewer** — Instantly inspect PDF title, author, page count, and more
- ✏️ **Metadata Editor** — Freely set PDF title, author, subject, and other metadata fields
- 🔒 **PDF Encryption** — Add password protection to safeguard sensitive documents
- 🔓 **PDF Decryption** — Remove password restrictions and restore full access
- 📝 **Text Extraction** — Extract text content from PDFs as plain text for easy re-editing
- 🔄 **Page Rotation** — Batch-rotate PDF pages with 90°/180°/270° options
- 📑 **Page Extraction** — Pull specific pages from a PDF into a new document
- ⚡ **Batch Compression** — Compress all PDFs in a folder with a single command
- 🌊 **Batch Watermark** — Apply a uniform watermark across all PDFs in a directory
- ✅ **File Validation** — Verify PDF integrity and quickly identify corrupted files

---

## 🚀 Quick Start

### Prerequisites

- **Python** 3.8 or later
- **pip** package manager

### Installation

```bash
# Install via pip (recommended)
pip install pdfpilot-cli

# Upgrade to the latest version
pip install --upgrade pdfpilot-cli
```

### Verify Installation

```bash
pdfpilot --version
```

If you see the version number, you're good to go — happy PDF processing!

---

## 📖 Detailed Usage Guide

### 1. 🔄 Merge PDFs (merge)

Combine multiple PDF files into one document:

```bash
# Merge specific files
pdfpilot merge input1.pdf input2.pdf input3.pdf -o merged.pdf

# Merge all PDFs in the current directory
pdfpilot merge *.pdf -o all-in-one.pdf
```

### 2. ✂️ Split PDF (split)

Split a PDF by page range:

```bash
# Extract pages 1-5
pdfpilot split document.pdf -p 1-5 -o part1.pdf

# Extract page 6 to the last page
pdfpilot split document.pdf -p 6-end -o part2.pdf

# Extract pages 1, 3, and 5
pdfpilot split document.pdf -p 1,3,5 -o selected.pdf
```

### 3. 📦 Compress PDF (compress)

Three quality tiers to choose from:

```bash
# Low quality (smallest file size, ideal for archiving)
pdfpilot compress input.pdf -o compressed.pdf -q low

# Medium quality (recommended for everyday use)
pdfpilot compress input.pdf -o compressed.pdf -q medium

# High quality (best visual fidelity)
pdfpilot compress input.pdf -o compressed.pdf -q high
```

### 4. 💧 Add Watermark (watermark)

Add custom text watermarks to your PDF:

```bash
# Add a "CONFIDENTIAL" watermark
pdfpilot watermark input.pdf -o watermarked.pdf -t "CONFIDENTIAL" -s 50 -o 0.3

# Add a diagonal watermark
pdfpilot watermark input.pdf -o watermarked.pdf -t "DRAFT" -a 45
```

### 5. 🔢 Add Page Numbers (number)

Add page numbers to your PDF:

```bash
# Add centered page numbers at the bottom
pdfpilot number input.pdf -o numbered.pdf

# Custom page number format
pdfpilot number input.pdf -o numbered.pdf -f "Page %d"
```

### 6. 📋 View Metadata (info)

Quickly inspect PDF file information:

```bash
# View file details
pdfpilot info document.pdf
```

Example output:
```
📄 File Info: document.pdf
   Title: Project Report
   Author: John Doe
   Pages: 42
   Created: 2025-01-15
   Size: 2.3 MB
```

### 7. ✏️ Set Metadata (meta)

Edit PDF metadata:

```bash
# Set title and author
pdfpilot meta document.pdf -t "Annual Report" -a "Jane Doe"

# Set full metadata
pdfpilot meta document.pdf --title "Annual Report" --author "Jane Doe" --subject "Financial Data" --keywords "2025,finance"
```

### 8. 🔒 Encrypt PDF (encrypt)

Add password protection to a PDF:

```bash
# Encrypt with a password
pdfpilot encrypt input.pdf -o encrypted.pdf -p "your_password"
```

### 9. 🔓 Decrypt PDF (decrypt)

Remove password protection from a PDF:

```bash
# Decrypt a PDF file
pdfpilot decrypt encrypted.pdf -o decrypted.pdf -p "your_password"
```

### 10. 📝 Extract Text (extract-text)

Extract text content from a PDF:

```bash
# Extract all text
pdfpilot extract-text document.pdf -o output.txt

# Extract text from specific pages
pdfpilot extract-text document.pdf -p 1-5 -o output.txt
```

### 11. 🔄 Rotate Pages (rotate)

Rotate PDF page orientation:

```bash
# Rotate 90 degrees clockwise
pdfpilot rotate input.pdf -o rotated.pdf -d 90

# Rotate 90 degrees counter-clockwise
pdfpilot rotate input.pdf -o rotated.pdf -d 270

# Rotate 180 degrees
pdfpilot rotate input.pdf -o rotated.pdf -d 180
```

### 12. 📑 Extract Pages (extract-pages)

Extract specific pages into a new file:

```bash
# Extract pages 1, 3, 5, and 7
pdfpilot extract-pages document.pdf -p 1,3,5,7 -o extracted.pdf

# Extract pages 10-20
pdfpilot extract-pages document.pdf -p 10-20 -o chapter2.pdf
```

### 13. ⚡ Batch Compress (batch-compress)

Compress all PDFs in a folder at once:

```bash
# Batch compress (medium quality)
pdfpilot batch-compress ./pdfs/ -q medium

# Batch compress to a specific output directory
pdfpilot batch-compress ./pdfs/ -o ./compressed/ -q low
```

### 14. 🌊 Batch Watermark (batch-watermark)

Apply a uniform watermark to all PDFs in a directory:

```bash
# Batch watermark
pdfpilot batch-watermark ./pdfs/ -t "Internal Use Only" -s 40

# Batch diagonal watermark
pdfpilot batch-watermark ./pdfs/ -t "CONFIDENTIAL" -a 30 -o 0.2
```

### 15. ✅ Validate File (validate)

Verify PDF file integrity:

```bash
# Validate a single file
pdfpilot validate document.pdf

# Validate multiple files
pdfpilot validate file1.pdf file2.pdf file3.pdf
```

Example output:
```
✅ document.pdf - File is valid
❌ corrupted.pdf - File is corrupted: missing data on page 3
✅ report.pdf - File is valid
```

---

## 💡 Design Philosophy & Roadmap

### 🏗️ Design Principles

PDFPilot-CLI is built around these core principles:

1. **Unix Philosophy**: Do one thing well — compose complex workflows through piping and chaining
2. **Progressive Complexity**: Sensible defaults out of the box, advanced options exposed on demand
3. **Friendly Error Handling**: Clear, actionable error messages to help you diagnose and fix issues fast
4. **Zero External Dependencies**: Core features rely solely on pypdf — fast installs, stable runtime

### 🗺️ Roadmap

#### v1.0.0 (Current) — Core Feature Complete
- ✅ 15 core PDF processing commands
- ✅ Robust CLI argument parsing
- ✅ Friendly error messages and help documentation

#### v1.1.0 — Experience Improvements
- 🔄 Progress bars for long-running batch operations
- 🔄 Auto-creation of output directories
- 🔄 Additional compression quality presets

#### v1.2.0 — Feature Expansion
- 📋 PDF-to-image conversion
- 🖼️ Image-to-PDF conversion
- 📊 PDF page reordering

#### v2.0.0 — Architecture Upgrade
- ⚡ Multi-threaded / async processing engine
- 🔌 Plugin system for custom extensions
- 🌐 Multi-language output support

---

## 📦 Installation & Packaging Guide

### Install from Source

```bash
# Clone the repository
git clone https://github.com/gitstq/PDFPilot-CLI.git
cd PDFPilot-CLI

# Install in editable mode
pip install -e .

# Or install directly
pip install .
```

### Build Distribution Packages

```bash
# Install build tools
pip install build

# Build wheel and sdist
python -m build
```

Build artifacts are located in the `dist/` directory, ready for distribution.

### Docker Deployment

```bash
# Pull the image
docker pull ghcr.io/gitstq/pdfpilot-cli:latest

# Process PDFs in a container
docker run -v /path/to/pdfs:/data pdfpilot-cli merge /data/a.pdf /data/b.pdf -o /data/merged.pdf
```

---

## 🤝 Contributing

We welcome and appreciate every contributor! Whether you've fixed a bug, added a new feature, or improved the documentation — every contribution makes PDFPilot-CLI better.

### How to Contribute

1. **Fork** this repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Commit your changes: `git commit -m 'feat: add your feature description'`
4. Push to the remote branch: `git push origin feature/your-feature-name`
5. Submit a **Pull Request**

### Commit Convention

Please follow the [Conventional Commits](https://www.conventionalcommits.org/) specification:

- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation update
- `refactor:` Code refactoring
- `test:` Test-related changes
- `chore:` Build/toolchain changes

### Code Style

- Follow PEP 8 coding standards
- Use **Black** for code formatting
- Use **isort** to organize import statements
- Write clear docstrings for all functions

---

## 📄 License

This project is licensed under the [MIT License](https://opensource.org/licenses/MIT).

```
MIT License

Copyright (c) 2025 PDFPilot-CLI Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

In short: you are free to use, modify, and distribute this software — the only requirement is to keep the copyright and license notices intact.

---

## 📬 Get in Touch

- 🐛 Bug Reports: [Open an Issue](https://github.com/gitstq/PDFPilot-CLI/issues)
- 💡 Feature Requests: [Start a Discussion](https://github.com/gitstq/PDFPilot-CLI/discussions)
- 📧 Email: Reach out via GitHub Profile

---

<p align="center">
  If you find PDFPilot-CLI helpful, please give it a ⭐ Star!<br/>
  Your support keeps us motivated to keep improving 💪
</p>
