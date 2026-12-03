# Hello World 示例程序

## 环境

- 操作系统：Ubuntu 20.04.6 LTS
- 编译器：g++ 9.4.0
- 编辑器：VSCode + C/C++ 扩展（ms-vscode.cpptools）

## 源码

`helloworld.cpp`：输出一行 `Hello World`。

## 编译与运行

命令行方式：

```bash
g++ helloworld.cpp -o helloworld
./helloworld
```

或在 VSCode 中打开 `helloworld.cpp`，按 F5 运行。首次运行时选择
`C/C++: g++ build and debug active file`，VSCode 会生成 `tasks.json`（编译）
和 `launch.json`（调试）两个配置文件，自动生成可执行文件。

## 关于配置文件

- `tasks.json`：编译任务，调用 `/usr/bin/g++`。
- `launch.json`：调试配置，用 gdb 运行生成的可执行文件。

这两个文件在 Ubuntu 项目里由 VSCode 放在 `.vscode/` 目录下，这里为方便查看
直接放在 `code/` 根目录。

注意 C++ 程序必须用 `g++` 编译。若误选 `gcc`，会出现
`undefined reference to std::cout` 链接错误。

## 运行结果

```
Hello World
```
