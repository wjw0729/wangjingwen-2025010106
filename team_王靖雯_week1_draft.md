# Week1 实验报告


**姓名：王靖雯    日期：2026-12-03**


https://github.com/wjw0729/wangjingwen-2025010106


## **1. 实验任务**


- 任务 1：安装 Windows 11 + Ubuntu 20.04 双系统

- 任务 2：VSCode 的安装与配置（Ubuntu 下安装、C++ 插件、运行 Hello World）

- 任务 3：Git 基本操作（init / config / add / commit / branch / remote / push）

- 任务 4：使用 Markdown 编写实验报告


## **2. 实现过程**


> 说明：下面按我实际操作的先后顺序记录，分为准备、远程仓库、系统安装、环境配置和报告撰写几个阶段。


### **2.1 前期准备：确认环境与压缩分区**


我先检查了电脑的启动方式和磁盘状态，确认系统以 UEFI 模式启动。


当时 C 盘的 BitLocker 还在后台解密，所以我等它解密完成后才开始调整分区。


在磁盘管理里压缩 D 盘时，我输入了 61440 MB。压缩后加上原有空闲空间，一共腾出约 138.13 GB 的未分配空间。
这部分空间我没有格式化，也没有新建卷，而是留到安装 Ubuntu 时再分区使用。


![分区压缩结果](imgs/partition.png)


### **2.2 Git 仓库与远程推送**


接着我在 GitHub 上建了 `wjw0729/week1` 仓库，并生成了只开放 Contents 读写权限的 fine-grained token。


然后在 PowerShell 里依次完成了初始化、配置用户名和邮箱、提交以及推送：


```bash
git init
git config --global user.name "王靖雯"
git config --global user.email "1083205161@qq.com"
git add .
git commit -m "week1 submit"
git branch -M main
git remote add origin https://github.com/wjw0729/wangjingwen-2025010106.git
git push -u origin main
```


推送完成后，我用 `git status`、`git log --oneline` 和 `git remote -v` 检查，确认 commit `58b0fd3` 已经上传成功。


终端显示 `main -> main`，刷新 GitHub 页面能看见 README.md 和这条提交记录。


![Git 提交成功](imgs/git_commit.png)


### **2.3 制作启动盘并安装 Ubuntu**


我先用 Rufus 把 Ubuntu 20.04.6 桌面版 ISO 写入 U 盘。


写入时设备选的是 U 盘，引导类型是这个 ISO，分区类型选 **GPT**，目标系统选 **UEFI（非 CSM）**，模式保持为 ISO 镜像模式。


启动阶段我按 F12 没有唤出启动菜单，于是改为进入 BIOS，把 Secure Boot 临时设为 Disabled，并把 U 盘调整到第一启动项。


重启后顺利进入 Ubuntu 安装程序，选择了“安装 Ubuntu”。


手动分区时（需要进行小心操作）：复用了原来 260 MB 的 EFI 分区，但没有勾选格式化，因为那里存着 Windows 的引导文件；另外新建了约 7.63 GB 的 SWAP 交换分区和约 130.5 GB 的 EXT4 根分区。


安装完成后重启，GRUB 菜单出现了 Windows 和 Ubuntu 两个选项。默认启动项设为 Ubuntu，由于第一次重启时启动菜单闪现太快，我把等待时间调整为 10 秒。


![Ubuntu 安装完成](imgs/ubuntu_installed.png)


![双系统启动菜单](imgs/grub_menu.jpg)


![Ubuntu 桌面](imgs/ubuntu_desktop.png)





![Ubuntu 用户名](imgs/ubuntu_user.png)


### **2.4 Ubuntu 基础配置**


进入 Ubuntu 后，先将 apt 源换成了中科大源 `mirrors.ustc.edu.cn`，然后更新软件列表，并安装后面会用到的几个工具。


```bash
sudo apt update
sudo apt install git vim curl build-essential -y
```

（此时若发现 Ubuntu 的无线网卡不能用，先用手机热点连接，保证网络畅通。）


装完后我用版本命令逐个确认，git 是 2.25.1，vim 是 8.1，curl 是 7.68.0，g++ 是 9.4.0，都能正常显示，说明工具已经装好了。


![Ubuntu 基础配置](imgs/ubuntu_tools.png)


### **2.5 VSCode 与 C++ Hello World**


我把提前下载好的 VSCode `.deb` 安装包复制到 Ubuntu 主目录，用 apt 安装，这样依赖会被自动补齐。


```bash
sudo apt install ./code_latest_amd64.deb -y
```


启动 VSCode 后，我在扩展商店里安装了 Microsoft 发布的 C/C++ 扩展（`ms-vscode.cpptools`，版本 1.35.6）。


![C++ 插件安装](imgs/cpp_extension.png)


接着新建 `helloworld.cpp`，写 Hello World 程序：


```cpp
#include <iostream>
int main() {
    std::cout << "Hello World" << std::endl;
    return 0;
}
```


（注意只选择含有 g++ 的选项）如果选了 gcc，会报 `undefined reference to std::cout`。


我删掉 `.vscode` 目录重新选择 `C/C++: g++ build and debug active file` 后，VSCode 自动生成 `tasks.json` 和 `launch.json`，终端输出 `Hello World`。


![Hello World 运行结果](imgs/helloworld.png)


### **2.6 报告撰写与预览**


最后用 Markdown 写这份实验报告，用标题、列表、代码块和图片把过程和结果整理出来。


写完后按 `Ctrl+Shift+V` 预览，确认图片能显示、排版没有乱，把文件放进提交目录。


## **3. 遇到的问题与解决方法**


### **问题 1：压缩 D 盘时受 C 盘 BitLocker 解密影响**


现象：一开始准备压缩 D 盘时，发现它不能安全调整分区。


解决方法：发现是电脑默认开启的 C 盘设备加密（BitLocker），所以先做了解密，并用 `manage-bde -status C:` 查看解密进度，一直等到状态变成“完全解密 / 0%”。


结果：之后再去压缩 D 盘，就顺利完成了。


### **问题 2：按 F12 没有出现启动菜单**


现象：安装时希望连续按 F12 直接选择 U 盘启动，但这台机器没有反应。


解决方法：改成进入 BIOS，在 Boot 选项里把 U 盘设为第一启动项，再把 Secure Boot 临时关掉。


结果：重启后顺利进入 Ubuntu 安装程序。


### **问题 3：Ubuntu 装好后无线网卡不可用，apt 安装工具时无法联网**


现象：一开始进入 Ubuntu 直接点开终端安装工具，发现终端报错。


原因：查找原因，有些网卡需要额外固件或专有驱动，而这些固件本身也要通过 apt 下载，于是形成了“要驱动先有网、要网先有驱动”的循环，这个问题无法靠 Ubuntu 自己解决。


解决方法：先用手机热点给 Ubuntu 临时联网，再执行 `sudo apt update` 和工具安装，最后把 `git vim curl build-essential` 装好。


### **问题 4：VSCode 运行 C++ 程序报 "undefined reference to std::cout"，且调试器提示 "program does not exist"**


现象：第一次运行 `helloworld.cpp` 时，我选择了 gcc 配置，结果终端报 `undefined reference to std::cout`，调试器提示找不到程序。


解决方法：判断是编译器选错：gcc 不会链接 C++ 标准库，所以 `std::cout` 找不到实现，应该用 g++。


结果：删掉项目里的 `.vscode` 目录后，重新选择 `C/C++: g++ build and debug active file`，VSCode 重新生成配置并成功编译，终端输出了 `Hello World`。


## **4. 总结与心得**


通过本周实验，完成了 Windows 11 + Ubuntu 20.04 双系统的搭建，也配好了 VSCode 的 C++ 开发环境。
以下是我的学习心得和总结：


**1. UEFI 与 BIOS 设置**


UEFI 是新式开机固件，BIOS 是传统固件。安装前确认电脑以 UEFI 模式启动，了解了 Secure Boot 的作用是拦截未签名程序。安装 Linux 时需要临时关闭 Secure Boot 并调整启动顺序，装完后再复查决定是否重新开启。


**2. 手动分区**


分区时出现了多个未分配空间，我一开始差点弄混。最后复用 260MB EFI 分区且不格式化，另外划分约 7.63GB SWAP 和约 130.5GB EXT4 根分区。EFI 是两个系统共用的启动分区，格式化会破坏 Windows 引导；SWAP 和 EXT4 则是 Ubuntu 自己使用的空间。


**3. GRUB 引导**


GRUB 是统一引导多个系统的程序。安装阶段需要先在 BIOS 里设置 U 盘启动，装完之后日常切换系统是在 GRUB 菜单里选择，而不是每次都进 BIOS 调整。


**4. VSCode 与 C++ 调试**


学会通过 tasks.json / launch.json 配置编译与调试，也理解了 C++ 程序必须用 g++ 而不是 gcc，否则不会链接 C++ 标准库，终端就会报错。


**5. Git 版本管理**


通过 `git init`、`git config`、`git add`、`git commit`、`git branch`、`git remote` 和 `git push`，我完成了从本地仓库到 GitHub 远程仓库的完整流程，也理解了 token 相当于一个有权限范围、会过期的专用密码，用它完成 HTTPS 推送时的身份验证。


**6. Markdown 写作**


按照要求使用标题、列表、代码块、图片等语法撰写结构清晰的实验报告，并通过预览检查图片路径和排版。



本次双系统安装让我感受到，安装完系统或软件之后必须复查，否则新环境可能和原有设置冲突。


比如 Ubuntu 的网络并不会自动继承 Windows 的联网状态，有些网卡需要额外固件或专有驱动，而下载固件又依赖网络，形成“要驱动先有网、要网先有驱动”的循环，不先检查，会耗费大量的时间。


我的处理方式是先用手机热点临时联网完成任务，之后还需要安装对应固件并复查 Wi-Fi。以后再安装系统或软件，先准备备用联网方式，并在装完后逐项检查启动项、网卡和编译环境是否正常。


另外，分区让我理解了双系统之间既要独立又要共用一部分：EFI 分区是两个系统共用启动文件的地方，不能当作普通资料盘；SWAP 和 EXT4 是 Ubuntu 自己使用的空间。资料共享应该放在普通数据分区里，而不是 EFI 分区。
