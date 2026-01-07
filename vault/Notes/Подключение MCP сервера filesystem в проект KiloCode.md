---
title: Подключение MCP сервера filesystem в проект KiloCode
author:
created: 2026-01-07
modified: 2026-01-07
tags:
  - MCP
  - filesystem
  - KiloCode
source:
aliases:
related:
description: Инструкция по настройке и подключению MCP сервера filesystem в проекте KiloCode с указанием правильных аргументов команды для локального доступа.
type: note
---

При подключении в проект MCP сервера **filesystem**, не сразу получилось прописать правильную настройку. Сервер не подключался, выдавал ошибку. Глобально подключать со всеми разрешениями мне не хотелось, всё таки есть риск, а локальной папкой проекта готов рискнуть ради удобства.

```json mcp.json fold
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": [
        "--package",
        "@modelcontextprotocol/server-filesystem",
        "mcp-server-filesystem",
        "I:/Obsidian"
      ],
      "disabled": false,
      "alwaysAllow": [
        "read_file",
        "read_text_file",
        "read_media_file",
        "read_multiple_files",
        "write_file",
        "edit_file",
        "create_directory",
        "list_directory",
        "list_directory_with_sizes",
        "directory_tree",
        "move_file",
        "search_files",
        "get_file_info",
        "list_allowed_directories"
      ]
    }
  }
}
```
---
***создан***: 2026-01-07