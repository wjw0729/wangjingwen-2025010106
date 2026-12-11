# Week2 实验报告


**姓名：王靖雯    日期：2026-12-07**


https://github.com/wjw0729/wangjingwen-2025010106


## **1. 实验任务**


- 任务 1：Linux 基础命令练习（文件管理、grep 搜索、apt 安装、进程管理）

- 任务 2：Python 基础编程练习（hello.py 输出问候语、sum.py 求和）

- 任务 3：ROS1 Noetic 安装验证（roscore、rosnode list、环境变量）

- 任务 4：catkin 工作空间与功能包（HelloWorld 节点、talker/listener 通信）

- 任务 5：Turtlesim 小乌龟基础（键盘控制、话题控制、Python 画圆）

- 附加题：多乌龟 launch + rqt_graph / rqt_plot


## **2. 实现过程**


### **2.1 Linux 基础命令练习**


文件管理命令：

```bash
mkdir -p ~/week2/task1
cd ~/week2/task1
touch 1.txt
echo "hello linux" > 1.txt
```

这几行是先在Home目录下建立练习目录 `week2/task1`， `touch` 建空文件、`echo >` 写入。

```bash
mv 1.txt 2.txt
ls -l
rm 2.txt
ls -l
```

移动文件位置，结果是能看见第一次 `ls -l` 运行时看见结果 `2.txt`（12 字节），`rm` 之后再进行第二次运行 `ls -l`，只剩 `total 0` 。

![文件创建移动删除](../imgs/t1_file.png)

图1 文件创建移动删除

```bash
mkdir -p ~/week2/task1/grepdemo/sub
echo "ROS Noetic" > ~/week2/task1/grepdemo/a.txt
echo "learn ROS" > ~/week2/task1/grepdemo/sub/b.txt
```

新建文件夹grepdemo，子目录sub，在a.txt 中写"ROS Noetic"，在b.txt中写"learn ROS" 。

```bash
grep -rn "ROS" ~/week2/task1/grepdemo
```

用grep命令查找grepdemo下面“ROS”这个关键字。



执行的时候 `a.txt` 那条报了 `Is a directory`（原因是先前将其写在第 3 节了），不过 `sub/b.txt` 写进去了。 `grep -rn` 的输出是：


```
/home/wang/week2/task1/grepdemo/sub/b.txt:1:learn ROS
```


结果里带着 `sub/b.txt`，说明子目录文件下的b.txt被查找成功，`:1:` 是行号。`-r`递归搜子目录，`-n`显示行号，也同样成功：

![grep 搜索关键字](../imgs/t1_grep.png)

图2 grep 搜索关键字

安装软件：


```bash
sudo apt install tree -y
dpkg -l | grep tree
```

用 apt 命令安装 `tree`，并用 `dpkg -l | grep tree` 确认：


输出 `ii  tree  1.8.0-1  amd64` ，显示版本号，说明安装成功。

![apt 安装与验证](../imgs/t1_apt.png)

图3 apt 安装与验证

进程管理：

制造后台进程，查看PID，并杀掉，再查一次进行确认


```bash
sleep 300 &
```

将系统故意设置为睡300秒，用`&`表示放在后台运行

```bash
ps -ef | grep "[s]leep"
kill 33301
```

查看PID，并利用查出的PID杀掉

```bash
ps -ef | grep "[s]leep"
```

再一次进行确认，是否完成此进程。


`ps` 里看到 `sleep 300` 的 PID 是 33301，`kill` 之后终端回了句 `[1]+  Terminated  sleep 300`。这里 `grep` 写成 `[s]leep`（而不是直接写 sleep），是为了不让 grep 自己那条命令混进结果里。

![ps 与 kill 进程管理](../imgs/t1_kill.png)

图4 ps 与 kill 进程管理

### **2.2 Python 基础编程练习**


先行输入命令：`python3 --version` ，确认版本即可。

创建hello.py

```bash
mkdir -p ~/week2/task2    
cd ~/week2/task2 
```

```bash         
gedit hello.py 
```  
用Ubuntu自带的图形文本编辑器，弹出一个类似记事本的窗口。     

在里面输入内容：

```python
print("Hello, Python!")
```


随后在终端`~/week2/task2` 目录下执行 `python3 hello.py`，终端输出 `Hello, Python!`。

![hello.py 运行](../imgs/t2_hello.png)

图5 hello.py 运行

同理创建新的记事本窗口 `sum.py` 用 `input()` 读两次输入、`int()` 转成整数再求和：


```python
a = int(input())
b = int(input())
print(a + b)
```


在终端中尝试输入，并输出是：


| 次数 | 第一次输入 | 第二次输入 | 实际输出 |
|---|---|---|---|
| 第 1 次 | 2 | 3 | 5 |
| 第 2 次 | -2 | 3 | 1 |


运行结果正确：

![sum.py 运行](../imgs/t2_sum.png)

图6 sum.py 运行

### **2.3 ROS1 Noetic 安装验证**

先检查电脑是否已经安装过ROS1 Noetic：

```bash
ls /opt/ros/noetic/setup.bash
```
返回路径，说明已经安装完成：

```bash
wang@wang-...:~$ ls /opt/ros/noetic/setup.bash
/opt/ros/noetic/setup.bash
```


在新的终端中输入并启动 `roscore`。
输出： `ROS_DISTRO: noetic`确认安装的是noetic版本
      `ros_comm version 1.17.4`通信库版本
      `started core service [/rosout]`核心服务运行，说明成功

![roscore 启动](../imgs/t3_roscore.png)

图7 roscore 启动

另开一个终端执行 `rosnode list`，列出来一个 `/rosout`。

![rosnode list](../imgs/t3_rosnode.png)

图8 rosnode list

最后确认环境变量加载成功：


```bash
echo $ROS_DISTRO
echo $ROS_PACKAGE_PATH
printenv | grep ROS
```


`ROS_DISTRO` 是 `noetic`，
`ROS_PACKAGE_PATH` 指向 `/opt/ros/noetic/share`，`printenv | grep ROS`
 并列出`ROS_MASTER_URI`、`ROS_ROOT` 等。

 说明加载成功

![ROS 环境变量](../imgs/t3_env.png)

图9 ROS 环境变量

### **2.4 catkin 工作空间与功能包**


先建工作空间并编译：


```bash
mkdir -p ~/catkin_ws/src
cd ~/catkin_ws/src
```

先建立新的任务的目录等，在`src`下面工作。


```bash
catkin_init_workspace
```
生成CMakeLists.txt链接文件，建立catkin的代码源区域。

```bash
cd ~/catkin_ws
catkin_make
```
让其自动生成另外两个目录.

```bash
source devel/setup.bash
```

将编译好的东西加入当前终端。


`catkin_make` 的输出是：Base path 是 `/home/wang/catkin_ws`，Source space 是 `src`，Devel space 是 `devel`。

![catkin_make 编译](../imgs/t4_catkin_make.png)

图10 catkin_make 编译

接着创建功能包，依赖选了 `std_msgs rospy roscpp`：


```bash
cd ~/catkin_ws/src
catkin_create_pkg beginner_tutorials std_msgs rospy roscpp
```

建一个名叫 beginner_tutorials 的功能包.

```bash
cd ~/catkin_ws
catkin_make
```

和上一段的source配合，环境配置完成。


命令输出 `Created file .../package.xml`、`Created file .../CMakeLists.txt`，还有 `Created folder .../include`、`Created folder .../src`。重新编译时输出里出现 `processing catkin package: 'beginner_tutorials'`，包就识别到了。

![功能包创建](../imgs/t4_package.png)

图11 功能包创建

#### **4.3 HelloWorld 节点**


在 `scripts/` 下写 `hello_ros.py`：


```python
#!/usr/bin/env python3
import rospy
```

用Python3的解释器执行，并引入ROS的Python库（输入完这两行命令，才能在后续写入ROS函数）


```python
rospy.init_node('hello_ros')
rospy.loginfo("Hello ROS!")
```

向roscore注册节点，同时向ROS日志中打印一句话（输出中应该会还有[INFO]的前缀,方便后续的调用与调试）


写完 `chmod +x hello_ros.py` 加执行权限，再 `rosrun beginner_tutorials hello_ros.py`，终端打印出 `[INFO] [...]: Hello ROS!`。

![HelloWorld 节点](../imgs/t4_hello_ros.png)

图12 HelloWorld 节点

#### **4.4 发布者与订阅者**


在 `scripts/` 下写两个脚本。talker 每 0.1 秒往 `/chatter` 发一条 String 消息：


```python
#!/usr/bin/env python3
import rospy
from std_msgs.msg import String

rospy.init_node('talker', anonymous=True)
pub = rospy.Publisher('chatter', String, queue_size=10)
rate = rospy.Rate(10)

count = 0
while not rospy.is_shutdown():
    msg = "hello world %d" % count
    pub.publish(msg)
    rospy.loginfo(msg)
    count += 1
    rate.sleep()
```

用 `rospy.Publisher` 建发布者，`rate = rospy.Rate(10)` 设定每秒发 10 次，循环里不断 `pub.publish(msg)` 发出去。

listener 订阅 `/chatter`，收到消息就回调打印：


```python
#!/usr/bin/env python3
import rospy
from std_msgs.msg import String

def callback(data):
    rospy.loginfo("I heard: %s" % data.data)

rospy.init_node('listener', anonymous=True)
rospy.Subscriber('chatter', String, callback)
rospy.spin()
```


`callback` 是收到消息后自动调用的函数，`queue_size=10` 是订阅者处理不过来时最多缓存 10 条消息，`rospy.spin()` 让 listener 保持运行、一直等消息。

改 `CMakeLists.txt`，在末尾加：


```cmake
catkin_install_python(PROGRAMS
  scripts/talker.py
  scripts/listener.py
  DESTINATION ${CATKIN_PACKAGE_BIN_DESTINATION}
)
```

![CMakeLists 新增部分](../imgs/t4_cmake.png)

图13 CMakeLists 新增部分

加完重新 `catkin_make` 并 `source devel/setup.bash`，把两个 Python 文件登记进去，`rosrun` 才找得到。

开三个终端：一个跑 `roscore`，一个跑 `rosrun beginner_tutorials talker.py`，一个跑 `rosrun beginner_tutorials listener.py`。talker 打印 `hello world 284`、285……，listener 那边跟着打印 `I heard: hello world 563`、564……，两边对得上。

![talker 发布](../imgs/t4_talker.png)

图14 talker 发布

![listener 订阅](../imgs/t4_listener.png)

图15 listener 订阅

用 `rqt_graph` 看通信关系，并切到 `Nodes / Topics` 视图，`/talker → /chatter → /listener` 三个有明显的逻辑关系。

![rqt_graph 通信关系](../imgs/t4_rqt_graph.png)

图16 rqt_graph 通信关系

**思考题**：把 listener 里的 `anonymous=True` 删掉（节点名固定为 `/listener`），先开第一个 listener，再开第二个。结果第一个 listener 终端最后打印：


```
shutdown request: [/listener] Reason: new node registered with same name
```


也就是第一个 listener 被自动关掉了。ROS 要求节点名唯一，第二个节点用 `/listener` 这个名字注册时，把先注册的同名节点顶掉了。加上 `anonymous=True` 会自动给节点名加随机后缀，就不会重名了。

![匿名节点思考题](../imgs/t4_anonymous.png)

图17 匿名节点思考题

### **2.5 Turtlesim 小乌龟基础**


#### **5.1 键盘控制**


保持 `roscore` 运行，一个终端启动仿真器：


```bash
rosrun turtlesim turtlesim_node
```

弹出小乌龟仿真窗口。另一个终端启动键盘控制节点：


```bash
rosrun turtlesim turtle_teleop_key
```


终端提示 `Reading from keyboard`、`Use arrow keys to move the turtle`。把这个终端保持为焦点，按方向键，小乌龟就可以在窗口中移动，并留下轨迹。

![键盘控制小乌龟](../imgs/t5_teleop.png)

图18 键盘控制小乌龟

#### **5.2 查看话题并从终端控制**


用 `rostopic list` 列出话题，找到 `/turtle1/cmd_vel` 和 `/turtle1/pose`。

再用 `rostopic info /turtle1/cmd_vel` 看详情，类型是 `geometry_msgs/Twist`，订阅者是 `/turtlesim`。


> 速度话题完整名称：`/turtle1/cmd_vel`；消息类型：`geometry_msgs/Twist`。

![速度话题查询](../imgs/t5_topics.png)

图19 速度话题查询

从终端发送前进指令：


```bash
rostopic pub -r 2 /turtle1/cmd_vel geometry_msgs/Twist '{linear: {x: 1.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}'
```


`-r 2` 是每秒发 2 次。小乌龟往前走，撞到边界停下，按 Ctrl+C 结束进程，回到新的指令窗口。

![终端发布速度指令](../imgs/t5_pub.png)

图20 终端发布速度指令

#### **5.3 用 Python 程序画圆**


在功能包的 `scripts/` 下写 `draw_circle.py`：


```python
#!/usr/bin/env python3
import rospy
from geometry_msgs.msg import Twist

rospy.init_node('draw_circle')
pub = rospy.Publisher('/turtle1/cmd_vel', Twist, queue_size=10)
rate = rospy.Rate(10)

vel = Twist()
vel.linear.x = 1.0
vel.angular.z = 1.0

while not rospy.is_shutdown():
    pub.publish(vel)
    rate.sleep()
```


把 `linear.x` 和 `angular.z` 都设成 1.0，小乌龟一边前进一边转向，轨迹就是圆。

同样要先 `chmod +x`，并在 `CMakeLists.txt` 末尾加 `catkin_install_python` 后重新编译。（但是要先进行确认 5.2 的 `rostopic pub` 已经停止运行，再运行新的指令）：


```bash
rosrun beginner_tutorials draw_circle.py
```


看到新的小乌龟画出一个圆，并且按照同样的轨迹，一直运动。

![Python 画圆](../imgs/t5_circle.png)

图21 Python 画圆

### **2.6 附加题：多乌龟 launch + 通信可视化**

多乌龟实际上就是将原来的乌龟程序和终端大体上进行模拟，在分别对两个终端进行控制：


按任务书的提示复用了 5.2 的 `rostopic pub` 命令。因为 `roslaunch` 会自动启动 `roscore`，由于在尝试一只乌龟运动的时候，多个终端会导致我的逻辑混乱，所以在附加题上，我只尽可能用新的终端，并尽可能的减少终端的数量：

先写 launch 文件，放在 `~/catkin_ws/src/beginner_tutorials/launch/multi_turtle.launch`：


```xml
<launch>
    <group ns="sim1">
        <node pkg="turtlesim" type="turtlesim_node" name="turtle1" output="screen" />
    </group>
    <group ns="sim2">
        <node pkg="turtlesim" type="turtlesim_node" name="turtle1" output="screen" />
    </group>
</launch>
```


`<group ns="...">` 给两组节点套上不同的命名空间。两个节点都叫 `turtle1`，加上 `sim1` / `sim2` 后完整名称变成 `/sim1/turtle1` 和 `/sim2/turtle1`，就不会冲突，弹出的两个仿真窗口也各自独立（launch 文件是运行时读的，写完不用重新 `catkin_make`）。

启动：


```bash
source ~/catkin_ws/devel/setup.bash
roslaunch beginner_tutorials multi_turtle.launch
```

先 `source` 让环境生效，`roslaunch` 一条命令把两只乌龟一起拉起来。终端日志里有 `/sim1/turtle1` 和 `/sim2/turtle1` 两个节点，`started core service [/rosout]` 说明 roscore 被自动拉起来了。屏幕上弹出两个 turtlesim 窗口。

![两个 turtlesim 实例](../imgs/t6_launch.png)

图22 两个 turtlesim 实例

用 `rostopic list | grep cmd_vel` 查两个实例各自的速度话题：


```
/sim1/turtle1/cmd_vel
/sim2/turtle1/cmd_vel
```


同样叫 `cmd_vel`，前面加上 `sim1` / `sim2` 就分开了，互不干扰。

然后分别给两个话题发指令。先发给 sim1，只有左边那只前进，右边不动：


```bash
rostopic pub -r 2 /sim1/turtle1/cmd_vel geometry_msgs/Twist '{linear: {x: 1.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}'
```

![单独控制 sim1](../imgs/t6_control_sim1.png)

图23 单独控制 sim1

停掉后再发给 sim2，把角速度 `angular.z` 设成 1.0，让它边走边转圈，这时只有右边那只动：


```bash
rostopic pub -r 2 /sim2/turtle1/cmd_vel geometry_msgs/Twist '{linear: {x: 1.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 1.0}}'
```

![单独控制 sim2](../imgs/t6_control_sim2.png)

图24 单独控制 sim2

向 `/sim1/turtle1/cmd_vel` 提供命令，需要看见只有 sim1乌龟在动；

同理，向 `/sim2/turtle1/cmd_vel` 输入指令，只有 sim2 动，两只可以分开控制。

保持 pub 运行，用 `rqt_graph` 看通信关系。节点图里 `/rostopic_3122_...` 这个发布节点连到 `/sim2/turtle1/cmd_vel`，再连到 `/sim2/turtle1` 节点，也就是发布节点 → 速度话题 → turtlesim 节点。

![rqt_graph 通信关系](../imgs/t6_rqt_graph.png)

图25 rqt_graph 通信关系

最后用 `rqt_plot /sim2/turtle1/cmd_vel/linear/x` 画 sim2 收到的线速度随时间变化的曲线（由于截屏需要接到全屏，所以最终得到的曲线可能有些短）：

![rqt_plot 速度曲线](../imgs/t6_rqt_plot.png)

图26 rqt_plot 速度曲线

## **3. 遇到的问题与解决方法**


### **问题 1：echo 写 a.txt 时报 "Is a directory"**


现象：执行 `echo "ROS Noetic" > .../grepdemo/a.txt` 时终端提示 `bash: .../a.txt: Is a directory`，内容没能写进去。


原因：`a.txt` 这个名字之前已经被建成了目录，原因是，我在上一行敲错代码，但是并没所有删除已经建立的目录，而是立马开始重新写一遍。所以重定向写不进去。


解决方法：用同层的 `sub/b.txt` 继续做搜索，`grep -rn` 照样搜到了关键字。把 `a.txt` 换个名字，或者先删掉那个同名目录，两条 echo 就可以同时出结果。


结果：搜索任务照常完成，没有因为报错而卡住。


### **问题 2：只敲 kill 报 usage 错误**


现象：执行 `kill` 时没带进程号，终端打印了 `kill: usage: kill [-s sigspec ...] pid ...`，进程没有被终止。


原因：`kill` 必须指定要终止的 PID，单独敲命令不知道要杀哪个进程，我以为是复制上一行的命令结果，并且还没有弄懂到底哪一个是PID码。


解决方法：先执行 `ps -ef | grep "[s]leep"` 查到目标进程的 PID（这次是 33301），再执行 `kill 33301`，随后提示 `[1]+ Terminated sleep 300`。


结果：再 `ps` 查一次，sleep 进程已经不在了。


### **问题 3：rqt_plot 曲线窗口是空的**


现象：附加题里执行 `rqt_plot /sim2/turtle1/cmd_vel/linear/x` 后，曲线区域只有网格，没有画出线。


原因：启动 rqt_plot 之前，我把正在发速度指令的 `rostopic pub` 用 Ctrl+C 停了，话题上没数据流动，rqt_plot 就采不到东西。终端里那条 `UserWarning: Tight layout not applied` 是 matplotlib 的布局提示，跟曲线为空没关系。


解决方法：重新执行 `rostopic pub -r 2 /sim2/turtle1/cmd_vel ...`，让它一直发（截图期间别按 Ctrl+C），再开 rqt_plot，y≈1.0 的位置就有线了。发得越久这条线越长，只要出现线段，就说明采到数据了。


结果：图上出现了一条 y≈1.0 的线段（线段较短，所以可能人会误判没有）。


## **4. 总结与心得**


通过本周实验，我完成了 Linux 基础命令、Python 基础编程、ROS Noetic 验证、catkin 工作空间与通信、Turtlesim 小乌龟控制这五项任务，还选做了多乌龟 launch 的附加题。


以下是我的学习心得和总结：


**1. Linux 命令是操作基础**


文件管理、`grep -rn`、apt 安装、`ps`/`kill` 这几样后面一直要用。尤其 `grep -rn`，能在多层目录里按内容搜关键字还带行号，查代码和日志时很顺手。


**2. Python 基础**


`hello.py` 用 `print()` 输出，`sum.py` 用 `input()` + `int()` 读整数求和。第二次我特意输了 -2 和 3，结果是 1，多次尝试，结果均是正常的。后面写 ROS 节点也是用 Python，所以可以当作功能的尝试。


**3. catkin 工作空间的目录结构**


`catkin_ws/src` 放源码，`devel` 放编译产物，`build` 是编译过程文件。每次新开终端要 `source devel/setup.bash`，不然 `rosrun` 找不到自己编译的节点。功能包得靠 `catkin_create_pkg` 建并声明依赖，Python 脚本要在 `CMakeLists.txt` 里加 `catkin_install_python` 才能被正确安装。


**4. topic 发布订阅**


talker 只管往 `/chatter` 发，listener 只管收，两边互不依赖。后来`rqt_graph` 把 `/talker → /chatter → /listener` 这个思维导图画出来了之后，这一项工作逻辑就显得很清楚了。


**5. anonymous 与节点重名**


思考题让我明白了 `anonymous=True` 的作用：它给节点名加随机后缀，保证同名节点能同时跑。删掉之后开第二个 listener，第一个会因为 "new node registered with same name" 被系统关掉。


**6. 小乌龟是控制闭环的入门模型**


键盘控制、终端 `rostopic pub`、Python 节点发 Twist，这三种方式其实都是往 `/turtle1/cmd_vel` 送速度指令。发指令、动起来、再看反馈决定下一步，这个闭环和真车是一样的。


**7. 命名空间把同名节点隔离开**


附加题里两只乌龟都叫 `turtle1`，加了 `sim1` / `sim2` 之后话题变成 `/sim1/turtle1/cmd_vel` 和 `/sim2/turtle1/cmd_vel`，往哪个发哪只动，互不干扰。以后多个模块就算名字撞了，也能这么分开。


**8. 感受与心得**



本周的错误是常见并且深刻的，ROS 里"跑不起来"多半不是代码写错，而是环境和权限没弄好。画圆的节点第一次没跑起来，是漏了 `chmod +x`；换了个终端 `rosrun` 找不到节点，是忘了 `source devel/setup.bash`；rqt_plot 没曲线，是发布早就停了。这些都跟算法没关系，就是流程上漏了一步。因此运行前先确认 roscore 在不在、环境变量 source 等、最好是按照节点有逻辑和顺序的检查是非常必要的。


让小乌龟在电脑上第一次动了起来，后续又可以下发不同的命令控制不同的乌龟，让我仿佛看见了小车在地面上缓慢移动，同时对我将来要完成的工作有了实际的感受。还有无论是在线上还是在线下，配置好通信环境，发布订阅，命名空间是所有物体能够跑起来的基础，正如附加题里两个命名空间又让我看到，同一套系统里可以各跑各的、互不干扰，依赖的或许就是提前配置好的环境的原因。