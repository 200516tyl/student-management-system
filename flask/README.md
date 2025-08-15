# 🎓 学生信息管理系统

> 基于Flask开发的现代化学生信息管理平台，支持学生和教师双端操作

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-2.3.3-green.svg)
![SQLite](https://img.shields.io/badge/SQLite-3-orange.svg)
![License](https://img.shields.io/badge/License-MIT-red.svg)

## ✨ 功能特性

### 👨‍🎓 学生端
- 🔐 安全注册与登录
- 📝 个人信息管理
- 📊 成绩查询与统计
- 🔒 密码加密存储

### 👨‍🏫 教师端
- 🔑 教师专用登录系统
- 👥 学生信息批量管理
- 📈 成绩录入与分析
- 📋 数据统计报表

## 🚀 快速开始

### 环境要求
- Python 3.7+
- pip 包管理器

### 安装运行

```bash
# 1. 克隆项目
git clone https://github.com/your-username/student-management-system.git
cd student-management-system

# 2. 安装依赖
pip install -r requirements.txt

# 3. 启动应用
python main.py

# 4. 访问系统
# 浏览器打开: http://localhost:5000
```

## 📁 项目结构

```
📦 flask/
├── 🐍 main.py              # 主应用入口
├── 📋 requirements.txt     # 项目依赖
├── 📖 README.md           # 项目说明
├── 🎨 static/             # 静态资源
│   └── style.css         # 样式文件
└── 📄 templates/          # 页面模板
    ├── in.html           # 系统首页
    ├── login.html        # 登录页面
    ├── register.html     # 学生注册
    ├── index.html        # 学生主页
    ├── teacher_*.html    # 教师端页面
    └── score_*.html      # 成绩相关页面
```

## 🛠️ 技术栈

| 技术 | 版本 | 用途 |
|------|------|------|
| Flask | 2.3.3 | Web框架 |
| SQLite | 3 | 数据库 |
| Werkzeug | 2.3.7 | 密码加密 |
| HTML5/CSS3 | - | 前端界面 |
| JavaScript | - | 交互逻辑 |

## 💾 数据库设计

### 用户表 (user)
```sql
CREATE TABLE user (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,     -- 学生用户名
    password TEXT,            -- 学生密码(加密)
    thername TEXT UNIQUE,     -- 教师用户名
    thpasswd TEXT            -- 教师密码(加密)
);
```

### 学生信息表 (student_score)
```sql
CREATE TABLE student_score (
    student_id INTEGER PRIMARY KEY,
    student_name TEXT NOT NULL,
    student_class TEXT,
    gender TEXT NOT NULL,
    student_phone INTEGER NOT NULL,
    student_bedroom INTEGER NOT NULL,
    student_age INTEGER NOT NULL,
    student_address TEXT NOT NULL
);
```

## 🔧 配置说明

- **数据库**: `data5.db` (自动创建)
- **调试模式**: 开发环境默认开启
- **会话管理**: Flask Session
- **密码加密**: Werkzeug PBKDF2

## 📸 系统截图

*（建议添加系统界面截图）*

## 🤝 贡献指南

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开 Pull Request

## 📝 开发计划

- [ ] 添加数据导入导出功能
- [ ] 集成图表统计分析
- [ ] 支持头像上传
- [ ] 移动端适配优化
- [ ] 多语言支持

## ⚠️ 注意事项

- 首次运行自动创建数据库
- 密码要求最少8位字符
- 生产环境请修改SECRET_KEY
- 定期备份数据库文件

## 📄 许可证

本项目基于 [MIT License](LICENSE) 开源协议

---

<div align="center">
  <p>⭐ 如果这个项目对你有帮助，请给个Star支持一下！</p>
  <p>Made with ❤️ by Developer</p>
</div>