# 🕐 TimeTrack-CLI

<p align="center">
  <strong>Lightweight Terminal Time Tracking & Productivity Analysis Engine</strong><br>
  <strong>轻量级终端时间追踪与生产力分析引擎</strong><br>
  <strong>輕量級終端時間追蹤與生產力分析引擎</strong>
</p>

<p align="center">
  <a href="#english">English</a> •
  <a href="#简体中文">简体中文</a> •
  <a href="#繁體中文">繁體中文</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.7+-blue.svg" alt="Python 3.7+">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="MIT License">
  <img src="https://img.shields.io/badge/Zero-Dependencies-brightgreen.svg" alt="Zero Dependencies">
  <img src="https://img.shields.io/badge/Platform-Cross--Platform-lightgrey.svg" alt="Cross Platform">
</p>

---

<a name="english"></a>
## 🎉 Introduction

TimeTrack-CLI is a **zero-dependency**, lightweight terminal-based time tracking and productivity analysis tool designed for developers, freelancers, and teams who want to track their time efficiently without leaving the terminal.

### ✨ Key Features

- 🚀 **Zero Dependencies** - Pure Python 3.7+, no external packages required
- ⏱️ **Task Time Tracking** - Start, pause, resume, and complete tasks with ease
- 📊 **Productivity Analytics** - Comprehensive statistics and time distribution analysis
- 🏷️ **Tag Management** - Categorize tasks with custom tags for better organization
- 📈 **Visual Reports** - Beautiful HTML reports with time breakdowns
- 📤 **Multi-Format Export** - Export data as JSON, CSV, or HTML
- 🔔 **Session Management** - Track multiple work sessions per task
- 💾 **Persistent Storage** - All data stored locally in JSON format
- 🎨 **Clean TUI** - Intuitive terminal user interface with emoji support

---

## 🚀 Quick Start

### Requirements

- Python 3.7 or higher
- Any operating system (Windows, macOS, Linux)

### Installation

#### Option 1: Direct Download

```bash
# Clone the repository
git clone https://github.com/gitstq/TimeTrack-CLI.git
cd TimeTrack-CLI

# Make it executable
chmod +x timetrack.py

# Optional: Install as a command
pip install -e .
```

#### Option 2: Using pip

```bash
pip install timetrack-cli
```

### Basic Usage

```bash
# Start a new task
timetrack start "Project Alpha" --tags work,urgent

# Check current status
timetrack status

# Pause the current task
timetrack pause

# List all tasks
timetrack list

# View productivity statistics
timetrack stats --days 7

# Export report to HTML
timetrack export --format html --output report.html
```

---

## 📖 Detailed Usage Guide

### Command Reference

| Command | Description | Example |
|---------|-------------|---------|
| `start` | Create and start a new task | `timetrack start "Task Name" --tags tag1,tag2` |
| `pause` | Pause the current or specified task | `timetrack pause [task_id]` |
| `stop` | Complete a task | `timetrack stop task_123456` |
| `list` | List all tasks | `timetrack list --status running` |
| `delete` | Delete a task | `timetrack delete task_123456` |
| `status` | Show current task status | `timetrack status` |
| `stats` | Show productivity statistics | `timetrack stats --days 30` |
| `export` | Export data | `timetrack export --format html --output report.html` |

### Task Management

```bash
# Create a task with description and tags
timetrack start "Develop Feature X" \
  --desc "Implementing the new authentication system" \
  --tags development,backend,urgent

# List only running tasks
timetrack list --status running

# List tasks with specific tag
timetrack list --tag work
```

### Productivity Analysis

```bash
# View statistics for the last 7 days
timetrack stats

# View statistics for the last 30 days
timetrack stats --days 30
```

### Data Export

```bash
# Export to JSON
timetrack export --format json --output data.json

# Export to CSV
timetrack export --format csv --output timesheet.csv

# Export to HTML report
timetrack export --format html --output report.html
```

---

## 💡 Design Philosophy

TimeTrack-CLI was built with the following principles:

1. **Simplicity** - No complex setup or configuration required
2. **Efficiency** - Track time without leaving your terminal
3. **Privacy** - All data stored locally, no cloud dependencies
4. **Portability** - Works on any system with Python 3.7+
5. **Extensibility** - Clean codebase for easy customization

### Future Roadmap

- [ ] Pomodoro timer integration
- [ ] Git commit time tracking
- [ ] Team collaboration features
- [ ] Plugin system for custom exporters
- [ ] Interactive TUI dashboard

---

## 📦 Development

### Setup Development Environment

```bash
git clone https://github.com/gitstq/TimeTrack-CLI.git
cd TimeTrack-CLI
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -e .
```

### Running Tests

```bash
python -m pytest tests/
```

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'feat: Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Commit Message Convention

We follow the [Conventional Commits](https://www.conventionalcommits.org/) specification:

- `feat:` New features
- `fix:` Bug fixes
- `docs:` Documentation changes
- `refactor:` Code refactoring
- `test:` Test additions/changes
- `chore:` Build process or auxiliary tool changes

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

<a name="简体中文"></a>
## 🎉 项目介绍

TimeTrack-CLI 是一个**零依赖**的轻量级终端时间追踪与生产力分析工具，专为希望在终端中高效追踪时间的开发者、自由职业者和团队设计。

### ✨ 核心特性

- 🚀 **零依赖** - 纯 Python 3.7+，无需外部包
- ⏱️ **任务时间追踪** - 轻松开始、暂停、恢复和完成任务
- 📊 **生产力分析** - 全面的统计和时间分布分析
- 🏷️ **标签管理** - 使用自定义标签分类任务
- 📈 **可视化报告** - 精美的时间分解 HTML 报告
- 📤 **多格式导出** - 支持 JSON、CSV、HTML 格式导出
- 🔔 **会话管理** - 追踪每个任务的多个工作会话
- 💾 **持久化存储** - 所有数据以 JSON 格式本地存储
- 🎨 **简洁 TUI** - 直观的终端用户界面，支持 emoji

---

## 🚀 快速开始

### 环境要求

- Python 3.7 或更高版本
- 任何操作系统（Windows、macOS、Linux）

### 安装

#### 方式 1：直接下载

```bash
# 克隆仓库
git clone https://github.com/gitstq/TimeTrack-CLI.git
cd TimeTrack-CLI

# 添加执行权限
chmod +x timetrack.py

# 可选：安装为系统命令
pip install -e .
```

#### 方式 2：使用 pip

```bash
pip install timetrack-cli
```

### 基本用法

```bash
# 开始新任务
timetrack start "项目 Alpha" --tags 工作,紧急

# 查看当前状态
timetrack status

# 暂停当前任务
timetrack pause

# 列出所有任务
timetrack list

# 查看生产力统计
timetrack stats --days 7

# 导出 HTML 报告
timetrack export --format html --output report.html
```

---

## 📖 详细使用指南

### 命令参考

| 命令 | 描述 | 示例 |
|---------|-------------|---------|
| `start` | 创建并开始新任务 | `timetrack start "任务名称" --tags 标签1,标签2` |
| `pause` | 暂停当前或指定任务 | `timetrack pause [task_id]` |
| `stop` | 完成任务 | `timetrack stop task_123456` |
| `list` | 列出所有任务 | `timetrack list --status running` |
| `delete` | 删除任务 | `timetrack delete task_123456` |
| `status` | 显示当前任务状态 | `timetrack status` |
| `stats` | 显示生产力统计 | `timetrack stats --days 30` |
| `export` | 导出数据 | `timetrack export --format html --output report.html` |

### 任务管理

```bash
# 创建带描述和标签的任务
timetrack start "开发功能 X" \
  --desc "实现新的认证系统" \
  --tags 开发,后端,紧急

# 仅列出运行中的任务
timetrack list --status running

# 列出特定标签的任务
timetrack list --tag 工作
```

### 生产力分析

```bash
# 查看最近 7 天的统计
timetrack stats

# 查看最近 30 天的统计
timetrack stats --days 30
```

### 数据导出

```bash
# 导出为 JSON
timetrack export --format json --output data.json

# 导出为 CSV
timetrack export --format csv --output timesheet.csv

# 导出为 HTML 报告
timetrack export --format html --output report.html
```

---

## 💡 设计理念

TimeTrack-CLI 遵循以下设计原则：

1. **简洁** - 无需复杂设置或配置
2. **高效** - 无需离开终端即可追踪时间
3. **隐私** - 所有数据本地存储，无云端依赖
4. **可移植** - 任何支持 Python 3.7+ 的系统均可运行
5. **可扩展** - 代码结构清晰，易于定制

### 未来规划

- [ ] 番茄钟集成
- [ ] Git 提交时间追踪
- [ ] 团队协作功能
- [ ] 自定义导出器插件系统
- [ ] 交互式 TUI 仪表板

---

## 📦 开发

### 设置开发环境

```bash
git clone https://github.com/gitstq/TimeTrack-CLI.git
cd TimeTrack-CLI
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -e .
```

### 运行测试

```bash
python -m pytest tests/
```

---

## 🤝 贡献指南

欢迎贡献！请随时提交 Pull Request。

1. Fork 本仓库
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'feat: 添加某个 AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开 Pull Request

### 提交信息规范

我们遵循 [Conventional Commits](https://www.conventionalcommits.org/) 规范：

- `feat:` 新功能
- `fix:` Bug 修复
- `docs:` 文档更改
- `refactor:` 代码重构
- `test:` 测试添加/修改
- `chore:` 构建过程或辅助工具更改

---

## 📄 开源协议

本项目采用 MIT 协议 - 查看 [LICENSE](LICENSE) 文件了解详情。

---

<a name="繁體中文"></a>
## 🎉 專案介紹

TimeTrack-CLI 是一個**零依賴**的輕量級終端時間追蹤與生產力分析工具，專為希望在終端中高效追蹤時間的開發者、自由職業者和團隊設計。

### ✨ 核心特性

- 🚀 **零依賴** - 純 Python 3.7+，無需外部套件
- ⏱️ **任務時間追蹤** - 輕鬆開始、暫停、恢復和完成任務
- 📊 **生產力分析** - 全面的統計和時間分布分析
- 🏷️ **標籤管理** - 使用自定義標籤分類任務
- 📈 **視覺化報告** - 精美的時間分解 HTML 報告
- 📤 **多格式匯出** - 支援 JSON、CSV、HTML 格式匯出
- 🔔 **會話管理** - 追蹤每個任務的多個工作會話
- 💾 **持久化儲存** - 所有資料以 JSON 格式本地儲存
- 🎨 **簡潔 TUI** - 直觀的終端使用者介面，支援 emoji

---

## 🚀 快速開始

### 環境要求

- Python 3.7 或更高版本
- 任何作業系統（Windows、macOS、Linux）

### 安裝

#### 方式 1：直接下載

```bash
# 克隆倉庫
git clone https://github.com/gitstq/TimeTrack-CLI.git
cd TimeTrack-CLI

# 添加執行權限
chmod +x timetrack.py

# 可選：安裝為系統命令
pip install -e .
```

#### 方式 2：使用 pip

```bash
pip install timetrack-cli
```

### 基本用法

```bash
# 開始新任務
timetrack start "專案 Alpha" --tags 工作,緊急

# 查看當前狀態
timetrack status

# 暫停當前任務
timetrack pause

# 列出所有任務
timetrack list

# 查看生產力統計
timetrack stats --days 7

# 匯出 HTML 報告
timetrack export --format html --output report.html
```

---

## 📖 詳細使用指南

### 命令參考

| 命令 | 描述 | 範例 |
|---------|-------------|---------|
| `start` | 建立並開始新任務 | `timetrack start "任務名稱" --tags 標籤1,標籤2` |
| `pause` | 暫停當前或指定任務 | `timetrack pause [task_id]` |
| `stop` | 完成任務 | `timetrack stop task_123456` |
| `list` | 列出所有任務 | `timetrack list --status running` |
| `delete` | 刪除任務 | `timetrack delete task_123456` |
| `status` | 顯示當前任務狀態 | `timetrack status` |
| `stats` | 顯示生產力統計 | `timetrack stats --days 30` |
| `export` | 匯出資料 | `timetrack export --format html --output report.html` |

### 任務管理

```bash
# 建立帶描述和標籤的任務
timetrack start "開發功能 X" \
  --desc "實現新的認證系統" \
  --tags 開發,後端,緊急

# 僅列出執行中的任務
timetrack list --status running

# 列出特定標籤的任務
timetrack list --tag 工作
```

### 生產力分析

```bash
# 查看最近 7 天的統計
timetrack stats

# 查看最近 30 天的統計
timetrack stats --days 30
```

### 資料匯出

```bash
# 匯出為 JSON
timetrack export --format json --output data.json

# 匯出為 CSV
timetrack export --format csv --output timesheet.csv

# 匯出為 HTML 報告
timetrack export --format html --output report.html
```

---

## 💡 設計理念

TimeTrack-CLI 遵循以下設計原則：

1. **簡潔** - 無需複雜設定或配置
2. **高效** - 無需離開終端即可追蹤時間
3. **隱私** - 所有資料本地儲存，無雲端依賴
4. **可移植** - 任何支援 Python 3.7+ 的系統均可執行
5. **可擴展** - 程式碼結構清晰，易於定製

### 未來規劃

- [ ] 番茄鐘整合
- [ ] Git 提交時間追蹤
- [ ] 團隊協作功能
- [ ] 自定義匯出器外掛系統
- [ ] 互動式 TUI 儀表板

---

## 📦 開發

### 設定開發環境

```bash
git clone https://github.com/gitstq/TimeTrack-CLI.git
cd TimeTrack-CLI
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -e .
```

### 執行測試

```bash
python -m pytest tests/
```

---

## 🤝 貢獻指南

歡迎貢獻！請隨時提交 Pull Request。

1. Fork 本倉庫
2. 建立功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'feat: 添加某個 AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 開啟 Pull Request

### 提交資訊規範

我們遵循 [Conventional Commits](https://www.conventionalcommits.org/) 規範：

- `feat:` 新功能
- `fix:` Bug 修復
- `docs:` 文件更改
- `refactor:` 程式碼重構
- `test:` 測試新增/修改
- `chore:` 構建過程或輔助工具更改

---

## 📄 開源協議

本專案採用 MIT 協議 - 檢視 [LICENSE](LICENSE) 檔案了解詳情。

---

## 🙏 致謝

感謝所有為這個專案做出貢獻的人！

<p align="center">
  Made with ❤️ by the TimeTrack Team
</p>
