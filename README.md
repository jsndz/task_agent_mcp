# Todo MCP

Creates a todo list in memory.

to connect to mcp in vscode: 
create file `.vscode/mcp.json`

and add content:
```json
{
  "servers": {
    "todo-server": {
      "command": "/project_path/venv/bin/python",
      "args": ["/project_path/main.py"]
    }
  }
}
```