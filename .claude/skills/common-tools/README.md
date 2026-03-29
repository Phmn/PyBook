# Common Tools Skill

通用工具集 - 提供常用的文件处理、文本分析等功能

## 安装

确保文件结构如下：
```
.claude/
└── skills/
    └── common-tools/
        ├── skill.toml
        ├── common_tools.py
        └── README.md
```

## 可用命令

### /hello [name]
打招呼 - 测试技能是否正常工作

**示例：**
```
/hello
/hello Claude
```

### /count-lines <filepath>
统计文件行数 - 统计指定文件的行数

**示例：**
```
/count-lines README.md
/count-lines .claude/skills/common-tools/common_tools.py
```

### /file-info <filepath>
获取文件信息 - 获取文件的详细信息

**示例：**
```
/file-info README.md
/file-info .claude/skills/common-tools/skill.toml
```

### /list-files [directory]
列出文件 - 列出指定目录下的文件

**示例：**
```
/list-files
/list-files .
/list-files .claude
```

## 测试

运行 Python 脚本进行测试：
```bash
python .claude/skills/common-tools/common_tools.py
```

## 扩展

要添加新的命令：

1. 在 `skill.toml` 中添加新命令的配置
2. 在 `common_tools.py` 中实现对应函数
3. 将函数添加到 `COMMANDS` 字典中

## 开发提示

- 函数应该返回字符串，以便在对话中显示
- 添加适当的错误处理
- 使用 `pathlib.Path` 处理路径以获得跨平台兼容性
- 在函数中添加文档字符串以便于维护
