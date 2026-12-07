# Week2 源码说明

## 环境

- 操作系统：Ubuntu 20.04.6 LTS
- ROS 版本：ROS Noetic
- 工作空间：catkin workspace（beginner_tutorials 功能包）

## 源码清单

| 文件 | 说明 |
|---|---|
| `hello.py` | Python 入门，输出 `Hello, Python!` |
| `sum.py` | 通过 `input()` 读入两个数并求和 |
| `hello_ros.py` | ROS 入门节点，打印 Hello ROS |
| `talker.py` | 话题发布节点，向 `chatter` 发布 hello world |
| `listener.py` | 话题订阅节点，订阅 `chatter` 并打印收到的消息 |
| `draw_circle.py` | 向 `/turtle1/cmd_vel` 发速度指令，让小乌龟画圆 |
| `multi_turtle.launch` | 同时启动两个命名空间（sim1 / sim2）下的小乌龟 |

## 运行方式

ROS 节点为 Python 脚本，需先赋予执行权限：

```bash
chmod +x hello_ros.py talker.py listener.py draw_circle.py
source ~/catkin_ws/devel/setup.bash
rosrun beginner_tutorials talker.py
rosrun beginner_tutorials listener.py
```

多乌龟实验用 `roslaunch` 启动（它会自动拉起 roscore）：

```bash
roslaunch beginner_tutorials multi_turtle.launch
```
