# Week2 实验报告


**姓名：王靖雯    日期：2026-12-07**


https://github.com/wjw0729/wangjingwen-2025010106


## **1. 实验任务**


- 任务 1：Linux 基础命令练习（文件管理、grep 搜索、apt 安装、进程管理）

- 任务 2：Python 基础编程练习（hello.py 输出问候语、sum.py 求和）

- 任务 3：ROS1 Noetic 安装验证（roscore、rosnode list、环境变量）

- 任务 4：catkin 工作空间与功能包（HelloWorld 节点、talker/listener 通信）

- 任务 5：Turtlesim 小乌龟基础（键盘控制、话题控制、Python 画圆）

- 附加题（选做）：多乌龟 launch + rqt_graph / rqt_plot


## **2. 实现过程**


> 说明：下面按我实际操作的先后顺序记录，截图对应的图片放在 imgs 目录下。


### **2.1 Linux 基础命令练习**


先熟悉文件管理。我在家目录下建了 `week2/task1` 当练习目录，用 `touch` 建空文件、`echo >` 写入内容、`mv` 改名、`rm` 删除：


```bash
mkdir -p ~/week2/task1
cd ~/week2/task1
touch 1.txt
echo "hello linux" > 1.txt
mv 1.txt 2.txt
ls -l
rm 2.txt
ls -l
```


第一次 `ls -l` 能看到 `2.txt`（12 字节），`rm` 之后第二次 `ls -l` 显示 `total 0`，文件确实被删掉了。


![文件创建移动删除](../imgs/t1_file.png)


接着用 `grep -rn` 在文件内容里搜关键字。我特意把关键字放进子目录 `sub`，这样能同时看出 `-r` 和 `-n` 的作用：


```bash
mkdir -p ~/week2/task1/grepdemo/sub
echo "ROS Noetic" > ~/week2/task1/grepdemo/a.txt
echo "learn ROS" > ~/week2/task1/grepdemo/sub/b.txt
grep -rn "ROS" ~/week2/task1/grepdemo
```


执行时 `a.txt` 那条报了 `Is a directory`（原因见第 3 节），不过 `sub/b.txt` 写成功了。这条 `grep -rn` 的输出是：


```
/home/wang/week2/task1/grepdemo/sub/b.txt:1:learn ROS
```


结果里出现了 `sub/b.txt`，说明 `-r` 递归进了子目录；`:1:` 是行号，说明 `-n` 生效了。


![grep 搜索关键字](../imgs/t1_grep.png)


然后是软件安装与验证。我用 apt 装了 `tree`，再用 `dpkg -l | grep tree` 确认：


```bash
sudo apt install tree -y
dpkg -l | grep tree
```


输出里有 `ii  tree  1.8.0-1  amd64` 这一行（`ii` 表示已正确安装），说明装上了。


![apt 安装与验证](../imgs/t1_apt.png)


最后是进程管理。我用 `sleep 300 &` 造了一个后台进程，`ps` 查到 PID 后用 `kill` 终止：


```bash
sleep 300 &
ps -ef | grep "[s]leep"
kill 33301
ps -ef | grep "[s]leep"
```


`ps` 输出里看到 `sleep 300` 的 PID 是 33301，`kill` 之后再查，终端提示 `[1]+  Terminated  sleep 300`，说明进程被终止了。写成 `[s]leep` 是为了避免 grep 命令本身出现在结果里。


![ps 与 kill 进程管理](../imgs/t1_kill.png)


### **2.2 Python 基础编程练习**


我用 `python3 --version` 确认了环境，显示 Python 3.8.10，可以直接用。

第一个脚本 `hello.py` 用 `print()` 输出问候语：


```python
print("Hello, Python!")
```


在 `~/week2/task2` 目录下执行 `python3 hello.py`，终端输出 `Hello, Python!`。


![hello.py 运行](../imgs/t2_hello.png)


第二个脚本 `sum.py` 用 `input()` 读两次输入、`int()` 转成整数再求和：


```python
a = int(input())
b = int(input())
print(a + b)
```


按要求运行了两次，输入和输出分别是：


| 次数 | 第一次输入 | 第二次输入 | 实际输出 |
|---|---|---|---|
| 第 1 次 | 2 | 3 | 5 |
| 第 2 次 | -2 | 5 | 3 |


两次结果都和预期一致。截图里能看到一组输入（2 和 3）和输出 5。


![sum.py 运行](../imgs/t2_sum.png)


### **2.3 ROS1 Noetic 安装验证**


先检查 `/opt/ros/noetic/setup.bash`，确认 Noetic 已经装好，所以直接进入验证。

在一个终端启动 `roscore`，输出里能看到 `ROS_DISTRO: noetic`、`ros_comm version 1.17.4`，最后出现 `started core service [/rosout]`，说明 ROS 主节点正常运行。


![roscore 启动](../imgs/t3_roscore.png)


在另一个终端执行 `rosnode list`，列出 `/rosout`，说明节点管理器能正确返回当前节点。


![rosnode list](../imgs/t3_rosnode.png)


最后检查环境变量：


```bash
echo $ROS_DISTRO
echo $ROS_PACKAGE_PATH
printenv | grep ROS
```


`ROS_DISTRO` 是 `noetic`，`ROS_PACKAGE_PATH` 指向 `/opt/ros/noetic/share`，`printenv | grep ROS` 还列出了 `ROS_MASTER_URI`、`ROS_ROOT` 等，说明 ROS 环境已经正确加载。


![ROS 环境变量](../imgs/t3_env.png)


### **2.4 catkin 工作空间与功能包**


先建工作空间并编译：


```bash
mkdir -p ~/catkin_ws/src
cd ~/catkin_ws/src
catkin_init_workspace
cd ~/catkin_ws
catkin_make
source devel/setup.bash
```


`catkin_make` 输出里能看到 Base path 是 `/home/wang/catkin_ws`，Source space 是 `src`，Devel space 是 `devel`，说明工作空间结构建对了。


![catkin_make 编译](../imgs/t4_catkin_make.png)


接着创建功能包，依赖选 `std_msgs rospy roscpp`：


```bash
cd ~/catkin_ws/src
catkin_create_pkg beginner_tutorials std_msgs rospy roscpp
cd ~/catkin_ws
catkin_make
```


命令输出 `Created file .../package.xml`、`Created file .../CMakeLists.txt` 和 `Created folder .../include`、`Created folder .../src`，功能包就建好了。重新编译的输出里出现 `processing catkin package: 'beginner_tutorials'`，说明包被识别到了。


![功能包创建](../imgs/t4_package.png)


#### **4.3 HelloWorld 节点**


在 `scripts/` 下写 `hello_ros.py`：


```python
#!/usr/bin/env python3
import rospy

rospy.init_node('hello_ros')
rospy.loginfo("Hello ROS!")
```


首行用 `#!/usr/bin/env python3` 是因为 Noetic 用 Python 3；写完 `chmod +x hello_ros.py` 加执行权限，然后 `rosrun beginner_tutorials hello_ros.py`。终端打印出 `[INFO] [...]: Hello ROS!`，节点成功注册并运行了。


![HelloWorld 节点](../imgs/t4_hello_ros.png)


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


`queue_size=10` 表示订阅者处理不过来时最多缓存 10 条消息；`rospy.spin()` 让 listener 一直挂着等消息。

改 `CMakeLists.txt`，在末尾加：


```cmake
catkin_install_python(PROGRAMS
  scripts/talker.py
  scripts/listener.py
  DESTINATION ${CATKIN_PACKAGE_BIN_DESTINATION}
)
```


![CMakeLists 新增部分](../imgs/t4_cmake.png)


加完重新 `catkin_make` 并 `source devel/setup.bash`，然后开三个终端：终端 1 跑 `roscore`，终端 2 跑 `rosrun beginner_tutorials talker.py`，终端 3 跑 `rosrun beginner_tutorials listener.py`。talker 打印 `hello world 284`、285……，listener 跟着打印 `I heard: hello world 563`、564……，消息确实通过 `/chatter` 传过去了。


![talker 发布](../imgs/t4_talker.png)


![listener 订阅](../imgs/t4_listener.png)


用 `rqt_graph` 看通信关系，选 `Nodes / Topics` 视图，能看到 `/talker → /chatter → /listener` 的连接，把发布订阅链路画了出来。


![rqt_graph 通信关系](../imgs/t4_rqt_graph.png)


**思考题**：把 listener 里的 `anonymous=True` 删掉（节点名固定为 `/listener`），先开第一个 listener，再开第二个。结果第一个 listener 终端最后打印：


```
shutdown request: [/listener] Reason: new node registered with same name
```


也就是**第一个 listener 被自动关闭了**。原因是 ROS 要求节点名唯一，第二个节点用了相同的名字 `/listener` 注册，系统就把先注册的同名节点踢掉了。`anonymous=True` 的作用正是给节点名自动加随机后缀，避免这种重名冲突。


![匿名节点思考题](../imgs/t4_anonymous.png)


### **2.5 Turtlesim 小乌龟基础**


#### **5.1 键盘控制**


保持 `roscore` 运行，一个终端启动仿真器：


```bash
rosrun turtlesim turtlesim_node
```


另一个终端启动键盘控制节点：


```bash
rosrun turtlesim turtle_teleop_key
```


终端提示 `Reading from keyboard`、`Use arrow keys to move the turtle`，保持该终端为焦点，按方向键，小乌龟在窗口里移动并留下轨迹。


![键盘控制小乌龟](../imgs/t5_teleop.png)


#### **5.2 查看话题并从终端控制**


用 `rostopic list` 找到 `/turtle1/cmd_vel` 和 `/turtle1/pose`，再用 `rostopic info /turtle1/cmd_vel` 确认：类型是 `geometry_msgs/Twist`，订阅者是 `/turtlesim`。


> 速度话题完整名称：`/turtle1/cmd_vel`；消息类型：`geometry_msgs/Twist`。


![速度话题查询](../imgs/t5_topics.png)


从终端发送前进指令：


```bash
rostopic pub -r 2 /turtle1/cmd_vel geometry_msgs/Twist '{linear: {x: 1.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}'
```


小乌龟向前移动，撞到边界停下；`-r 2` 表示每秒发送 2 次，按 Ctrl+C 停止。


![终端发布速度指令](../imgs/t5_pub.png)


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


把 `linear.x` 和 `angular.z` 都设成 1.0，让小乌龟一边前进一边转向，轨迹就是圆形。同样 `chmod +x`，并在 `CMakeLists.txt` 末尾加 `catkin_install_python` 后重新编译，确认 5.2 的 `rostopic pub` 已停止，再运行：


```bash
rosrun beginner_tutorials draw_circle.py
```


小乌龟画出圆形轨迹。


![Python 画圆](../imgs/t5_circle.png)


### **2.6 附加题：多乌龟 launch + 通信可视化**


这道题是选做的。我没有改写 5.3 的画圆程序，只按任务书的提示复用了 5.2 的 `rostopic pub` 命令。因为 `roslaunch` 会自动启动 `roscore`，全程没有单独开 roscore 终端，只用了三个终端。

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


`<group ns="...">` 给两组节点套上不同的命名空间。两个节点都叫 `turtle1`，但完整名称变成 `/sim1/turtle1` 和 `/sim2/turtle1`，所以互不冲突，弹出的两个仿真窗口也各自独立。launch 文件是运行时读取的，写完不用重新 `catkin_make`。

启动：


```bash
source ~/catkin_ws/devel/setup.bash
roslaunch beginner_tutorials multi_turtle.launch
```


终端日志里能看到 `/sim1/turtle1` 和 `/sim2/turtle1` 两个节点，`started core service [/rosout]` 说明 roscore 被自动拉起来了；屏幕上弹出两个 turtlesim 窗口。


![两个 turtlesim 实例](../imgs/t6_launch.png)


用 `rostopic list | grep cmd_vel` 查两个实例各自的速度话题：


```
/sim1/turtle1/cmd_vel
/sim2/turtle1/cmd_vel
```


这就是命名空间的作用：同样叫 `cmd_vel`，前面加上 `sim1` / `sim2` 就互不干扰。

然后分别给两个话题发指令。先发给 sim1，只有左边那只前进，右边不动：


```bash
rostopic pub -r 2 /sim1/turtle1/cmd_vel geometry_msgs/Twist '{linear: {x: 1.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}'
```


![单独控制 sim1](../imgs/t6_control_sim1.png)


停掉后再发给 sim2，把角速度 `angular.z` 设成 1.0，让它边走边转圈，此时只有右边那只动：


```bash
rostopic pub -r 2 /sim2/turtle1/cmd_vel geometry_msgs/Twist '{linear: {x: 1.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 1.0}}'
```


![单独控制 sim2](../imgs/t6_control_sim2.png)


向 `/sim1/turtle1/cmd_vel` 发指令只有 sim1 动，向 `/sim2/turtle1/cmd_vel` 发只有 sim2 动，说明两个实例可以被单独控制。

保持 pub 运行，用 `rqt_graph` 看通信关系。节点图里能看到 `/rostopic_3122_...` 这个发布节点连到 `/sim2/turtle1/cmd_vel`，再连到 `/sim2/turtle1` 节点，链路是"发布节点 → 速度话题 → turtlesim 节点"。


![rqt_graph 通信关系](../imgs/t6_rqt_graph.png)


最后用 `rqt_plot /sim2/turtle1/cmd_vel/linear/x` 画 sim2 收到的线速度随时间变化的曲线：


![rqt_plot 速度曲线](../imgs/t6_rqt_plot.png)


## **3. 遇到的问题与解决方法**


### **问题 1：echo 写 a.txt 时报 "Is a directory"**


现象：执行 `echo "ROS Noetic" > .../grepdemo/a.txt` 时终端提示 `bash: .../a.txt: Is a directory`，内容没能写进去。


原因：`a.txt` 这个名字之前已经被建成了目录，所以重定向无法把内容写进去。


解决方法：这次没有停下来纠结，直接用同层的 `sub/b.txt` 继续完成搜索；`grep -rn` 照样搜到了关键字，`-r` 和 `-n` 的作用也能从输出里看出来。事后回看，把 `a.txt` 换成别的文件名，或者先删掉这个同名目录，就能让两条 echo 都成功。


结果：搜索任务照常完成，没有因为这个报错卡住。


### **问题 2：只敲 kill 报 usage 错误**


现象：执行 `kill` 时没有带进程号，终端打印了 `kill: usage: kill [-s sigspec ...] pid ...`，进程没有被终止。


原因：`kill` 必须指定要终止的 PID，单独敲命令不知道要杀哪个进程。


解决方法：先执行 `ps -ef | grep "[s]leep"` 查到目标进程的 PID（这次是 33301），再执行 `kill 33301`，随后提示 `[1]+ Terminated sleep 300`。


结果：再次 `ps` 查询时 sleep 进程已经不在了，确认被终止。


### **问题 3：rqt_plot 曲线窗口是空的**


现象：附加题里执行 `rqt_plot /sim2/turtle1/cmd_vel/linear/x` 后，曲线区域只有网格，没有画出线。


原因：启动 rqt_plot 之前，把正在发速度指令的 `rostopic pub` 用 Ctrl+C 停掉了，话题上没有数据在流动，rqt_plot 自然采不到数据。终端里那条 `UserWarning: Tight layout not applied` 只是 matplotlib 的布局提示，和曲线为空无关。


解决方法：重新执行 `rostopic pub -r 2 /sim2/turtle1/cmd_vel ...` 并保持它持续发送（截图期间不要 Ctrl+C），再开 rqt_plot，就能在 y≈1.0 处画出线速度曲线。发布持续的时间越长，这条线越长；只要出现线段，就说明 rqt_plot 已经采到了话题上的数据。


结果：图上出现了一条 y≈1.0 的线段，说明它采到了话题数据，曲线图可用。


## **4. 总结与心得**


通过本周实验，我完成了 Linux 基础命令、Python 基础编程、ROS Noetic 验证、catkin 工作空间与通信、Turtlesim 小乌龟控制这五项任务，并选做了多乌龟 launch 的附加题。
以下是我的学习心得和总结：


**1. Linux 命令是操作基础**


文件管理、`grep -rn`、apt 安装、`ps`/`kill` 这些命令贯穿整个 ROS 学习过程。尤其是 `grep -rn`，能在多层目录里按内容搜关键字并带出行号，查代码和日志时很实用。


**2. Python 是 ROS 节点的常用语言**


`hello.py` 用 `print()` 输出，`sum.py` 用 `input()` + `int()` 读入整数求和，第二次输入 -2 和 5 得到 3，让我确认了负数输入也能正确处理。这部分是后面写 ROS 节点的基础。


**3. catkin 工作空间的目录结构**


`catkin_ws/src` 放源码，`devel` 放编译产物，`build` 是编译过程文件。每次新开终端要 `source devel/setup.bash`，否则 `rosrun` 找不到自己编译的节点。功能包要靠 `catkin_create_pkg` 创建并声明依赖，Python 脚本要在 `CMakeLists.txt` 里加 `catkin_install_python` 才能被正确安装。


**4. topic 发布订阅是 ROS 的核心通信方式**


talker 只管往 `/chatter` 发消息，listener 只管订阅，两者互不依赖。`rqt_graph` 把这条链路画出来后，`/talker → /chatter → /listener` 的关系一目了然。这正是小组协作时各模块并行开发、靠话题对接的基础。


**5. anonymous 与节点重名**


思考题让我理解了 `anonymous=True` 的意义：它给节点名加随机后缀，保证同名节点能同时运行。删掉后开第二个 listener，第一个会因为"new node registered with same name"被系统关闭。


**6. 小乌龟是控制闭环的入门模型**


键盘控制、终端 `rostopic pub` 发速度、Python 节点发 Twist 画圆，三种方式本质都是往 `/turtle1/cmd_vel` 发速度指令。理解了"发指令 → 执行机构运动 → 观察反馈"这个闭环，将来换成真实无人车底盘，逻辑是一样的。


**7. 命名空间把同名节点隔离开**


附加题里两个乌龟节点都叫 `turtle1`，靠 `sim1` / `sim2` 两个命名空间，话题就变成了 `/sim1/turtle1/cmd_vel` 和 `/sim2/turtle1/cmd_vel`。分别往这两个话题发指令，只有对应的那只动——这就是命名空间实现的隔离。对小组项目来说，多个模块即使用相同的节点名和话题名，也能靠命名空间各管各的，不会互相串扰。


**8. 踩坑之后的体会**


本周有几个小失误：`echo` 写文件时报 `Is a directory`（同名路径已经是目录）、`kill` 没带 PID 报 usage、rqt_plot 曲线为空是因为提前停了 pub。这些都没有卡住任务，因为报错信息本身指出了问题所在——先看报错再动手，比死记命令更重要。


这周下来我最大的感受是，ROS 里"跑不起来"多半不是代码写错，而是环境和权限没准备好。画圆的节点第一次跑不起来，是因为漏了 `chmod +x`；换了终端 `rosrun` 找不到节点，是因为忘了 `source devel/setup.bash`；rqt_plot 没曲线，是因为发布早就停了。这些问题都和算法无关，纯粹是流程上的疏忽。所以我现在形成一个习惯：运行前先确认 roscore 在不在、环境变量有没有 source、脚本有没有执行权限，按顺序排查，比出了问题乱试要快得多。


另外，小乌龟这个实验看着简单，其实把自动驾驶最核心的一条链浓缩进去了：我发一个速度指令，轮子转、车动，再通过位置反馈决定下一步怎么走。附加题的两个命名空间又让我看到，同一套系统里可以跑多个互不干扰的对象——这也正是小组五个人能把各自的模块并行写、最后接到一起的原因。接下来做真实无人车时，换的只是底盘和传感器，话题通信、命名空间、发布订阅这套思路是通用的。
