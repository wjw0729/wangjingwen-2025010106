# Week3 实验报告


**姓名：王靖雯    日期：2026-12-15**


https://github.com/wjw0729/wangjingwen-2025010106


## **1. 实验任务**


- 任务 1：编写 Python 服务端和客户端，实现两整数求和的 ROS 服务

- 任务 2：构建车体与传感器的三维 TF 树

- 任务 3：在 RViz 中对比参考系

- 任务 4：构建四轮仿真车，录制并回放运动


## **2. 实现过程**


Week3 实验是 Week2 的延续，仍使用 Ubuntu 20.04、ROS Noetic、Python3 与 catkin 工作空间。任务 1 复用已有的 `beginner_tutorials` 功能包，任务 2、3 使用单实例 Turtlesim。操作前先加载 ROS 环境：

```bash
source /opt/ros/noetic/setup.bash
source ~/catkin_ws/devel/setup.bash
rosversion -d
rospack find beginner_tutorials
```

`rosversion -d` 输出 `noetic`，`rospack find beginner_tutorials` 返回功能包路径，确认环境已正确加载。按任务书一次性安装所需工具包（tf2_tools、graphviz、rviz、Gazebo 相关组件、teleop_twist_keyboard、xacro 等），避免后续任务因缺少依赖中断：

![环境加载与验证](../imgs/t0_env_check.png)

图1 加载 ROS 环境并验证版本与功能包路径

上述环境在一个终端加载后，另开一个固定终端启动 ROS 主节点，本周四个任务共用这一个 `roscore`：

```bash
roscore
```

终端出现 `started core service [/rosout]` 即表示主节点就绪，后续任务不要再关闭它。


### **2.1 任务 1：两整数求和的服务**


先定义服务接口，在 `srv/AddTwoInts.srv` 中写入以下服务定义：

```
int64 a
int64 b
---
int64 sum
```

`---` 分隔请求与响应，字段类型均为 `int64`。写入后用 `cat` 核对，文件内容为四行：

![srv 定义](../imgs/t1_srv_def.png)

图2 srv 定义


`srv/AddTwoInts.srv` 是纯文本定义文件，Python 无法直接导入，需要在配置文件中登记并由 catkin 生成对应的 Python 模块。在 `package.xml` 中声明编译期依赖 `message_generation` 与运行期依赖 `message_runtime`；在 `CMakeLists.txt` 中添加 `find_package(... message_generation)`、`add_service_files(FILES AddTwoInts.srv)` 与 `generate_messages(DEPENDENCIES std_msgs)`，并用 `catkin_install_python` 登记两个脚本。配置文件采用整份覆盖的方式写入，避免局部追加破坏原有结构。

配置完成，并写入后编译并加以验证：


```bash
cd ~/catkin_ws
catkin_make
source devel/setup.bash
rossrv show beginner_tutorials/AddTwoInts
python3 -c "from beginner_tutorials.srv import AddTwoInts, AddTwoIntsResponse; print('OK 服务模块生成成功')"
```

编译后执行两道验证：第一道用 `rossrv show` 将服务类型定义原样打印出来，确认定义无误；第二道用 Python 模块导入测试模拟服务端脚本 import 生成的服务类，确认 Python 可以正常导入。两道验证的输出如下：

![编译与 rossrv 验证](../imgs/t1_build_rossrv.png)

图3 编译生成服务类型与 rossrv 验证


服务端脚本 `scripts/add_two_ints_server.py` 注册 `/add_two_ints` 服务，在 `handle_add_two_ints` 中计算 `req.a + req.b`，通过 `AddTwoIntsResponse(result)` 返回，并由 `rospy.spin()` 保持服务持续可用：

```python
def handle_add_two_ints(req):
    result = req.a + req.b
    rospy.loginfo("Received: a=%d, b=%d, sum=%d" % (req.a, req.b, result))
    return AddTwoIntsResponse(result)

def add_two_ints_server():
    rospy.init_node('add_two_ints_server')
    rospy.Service('/add_two_ints', AddTwoInts, handle_add_two_ints)
    rospy.spin()
```

客户端脚本 `scripts/add_two_ints_client.py` 从命令行读取两个整数，经 `wait_for_service('/add_two_ints')` 等待服务就绪后，使用 `ServiceProxy` 发送请求并打印 `resp.sum`。其核心逻辑如下：

```python
def add_two_ints_client(x, y):
    rospy.wait_for_service('/add_two_ints')
    try:
        add_two_ints = rospy.ServiceProxy('/add_two_ints', AddTwoInts)
        resp = add_two_ints(x, y)
        return resp.sum
    except rospy.ServiceException as e:
        rospy.logerr("Service call failed: %s" % e)
```

其中 `wait_for_service` 阻塞等待服务上线，服务未启动时会一直等待而不直接报错；`ServiceProxy` 按服务类型打包请求，调用后从响应的 `sum` 字段取出结果。Python 脚本需先赋予执行权限：

```bash
chmod +x ~/catkin_ws/src/beginner_tutorials/scripts/*.py
```

运行时先启动服务端（新终端需先执行 `source /opt/ros/noetic/setup.bash` 与 `source ~/catkin_ws/devel/setup.bash`，再运行 `rosrun beginner_tutorials add_two_ints_server.py`），终端输出 `Service /add_two_ints is ready.` 表示服务就绪；随后在另一终端执行客户端：

```bash
rosrun beginner_tutorials add_two_ints_client.py 3 5
rosrun beginner_tutorials add_two_ints_client.py -2 7
```

两次调用分别输出 `3 + 5 = 8` 与 `-2 + 7 = 5`，其中第二组使用负数，以验证计算的正确性：

![客户端结果](../imgs/t1_client.png)

图4 客户端返回结果


服务端窗口同步输出 `Received: a=3, b=5, sum=8` 与 `Received: a=-2, b=7, sum=5`，两次请求均被处理且结果正确：

![服务端日志](../imgs/t1_server.png)

图5 服务端接收与计算日志


请求与响应的分工如下：**请求由客户端发出**，客户端将命令行中的两个整数封装为 `AddTwoInts` 请求，通过 `/add_two_ints` 发送至服务端；**结果由服务端计算并返回**，服务端在 `handle_add_two_ints` 中完成加法运算，将 `sum` 写入响应回传，客户端仅负责显示。服务端在 `rospy.spin()` 驱动下持续监听，因此无需重启即可处理第二次请求。


### **2.2 任务 2：车体与传感器的三维 TF 树**


先终止任务 1 的服务端进程，保留 roscore持续运行。任务 2、3 使用系统时间，执行：

```bash
rosparam set /use_sim_time false
```

启动 Turtlesim 与键盘控制节点：

```bash
rosrun turtlesim turtlesim_node
rosrun turtlesim turtle_teleop_key
```

需在 TF 节点开始发布后再控制乌龟移动，以保证初始位移被正确记录。目标 TF 树结构如下：

```
odom
└── base_link
    ├── laser
    ├── imu_link
    └── camera_link
        └── camera_optical_frame
```

**动态 TF** 由 `scripts/pose_to_tf.py` 发布。脚本订阅 `/turtle1/pose`，在回调中通过 `tf2_ros.TransformBroadcaster` 发布 `odom → base_link` 变换。以首帧的 X、Y 坐标作为原点，平移量为相对首帧的位移；旋转由偏航角 `theta` 转换为四元数，时间戳取 `rospy.Time.now()`。回调函数核心代码如下：

```python
def pose_callback(msg):
    global first_pose
    if first_pose is None:
        first_pose = (msg.x, msg.y)
    br = tf2_ros.TransformBroadcaster()
    t = TransformStamped()
    t.header.stamp = rospy.Time.now()
    t.header.frame_id = 'odom'
    t.child_frame_id = 'base_link'
    t.transform.translation.x = msg.x - first_pose[0]
    t.transform.translation.y = msg.y - first_pose[1]
    t.transform.translation.z = 0.0
    t.transform.rotation.z = math.sin(msg.theta / 2.0)
    t.transform.rotation.w = math.cos(msg.theta / 2.0)
    br.sendTransform(t)

def main():
    rospy.init_node('pose_to_tf')
    rospy.Subscriber('/turtle1/pose', Pose, pose_callback)
    rospy.spin()
```

四元数的 z、w 分别取 `sin(theta/2)` 与 `cos(theta/2)`，x、y 保持为 0，对应绕 Z 轴的平面旋转。脚本写入后重新执行 `catkin_make`，并以 `rosrun beginner_tutorials pose_to_tf.py` 启动。

**静态 TF** 通过 `week3_static_tf.launch` 启动四个 `static_transform_publisher`，参数顺序为 `x y z yaw pitch roll 父坐标系 子坐标系`：

```xml
<node pkg="tf2_ros" type="static_transform_publisher" name="camera_tf"
      args="0.20 0 0.30 0 0 0 base_link camera_link" />
<node pkg="tf2_ros" type="static_transform_publisher" name="laser_tf"
      args="0.10 0 0.15 0 0 0 base_link laser" />
<node pkg="tf2_ros" type="static_transform_publisher" name="imu_tf"
      args="0 0 0.05 0 0 0 base_link imu_link" />
<node pkg="tf2_ros" type="static_transform_publisher" name="camera_optical_tf"
      args="0 0 0 -1.5708 0 -1.5708 camera_link camera_optical_frame" />
```

将文件保存为 `launch/week3_static_tf.launch` 后，用一条命令启动四个静态广播器：

```bash
roslaunch beginner_tutorials week3_static_tf.launch
```

启动后四条静态变换常驻，可用 `tf_echo` 核对，其父子关系、平移与方向如下：

| 父坐标系 | 子坐标系 | 三维平移 (m) | 方向 |
|---|---|---|---|
| base_link | camera_link | (0.20, 0, 0.30) | 与车体一致，无旋转 |
| base_link | laser | (0.10, 0, 0.15) | 与车体一致，无旋转 |
| base_link | imu_link | (0, 0, 0.05) | 与车体一致，无旋转 |
| camera_link | camera_optical_frame | (0, 0, 0) | 绕 X 轴 -90°、再绕 Z 轴 -90° |

相机安装系相对车体沿 X 轴前移 0.20 m、沿 Z 轴上移 0.30 m。相机光学坐标系遵循 REP 103：Z 轴沿光轴指向前方，X 轴指向图像右侧，Y 轴指向图像下方。安装系为 X 前、Y 左、Z 上，与光学系轴向不一致，因此需绕 X 轴旋转 -90°、再绕 Z 轴旋转 -90°，其中 `-1.5708` 即 -π/2 弧度。

使用 `tf_echo` 逐条校验相对位姿。先查询相机光学系相对 odom：

```bash
rosrun tf tf_echo odom camera_optical_frame
```

输出 Translation 为 `[0.200, 0.000, 0.300]`，Rotation 的 RPY 为 `[-90.000, -0.000, -90.000]`，与安装偏移和光学系旋转一致：

![tf_echo 相机光学系相对 odom](../imgs/t2_tf_camera.png)

图6 tf_echo 查询相机光学系相对 odom


再查询相机安装系相对其直接父坐标系 base_link：

```bash
rosrun tf tf_echo base_link camera_link
```

Translation 恒为 `[0.200, 0.000, 0.300]`，Rotation 三个角均为 0：

![tf_echo 相机相对车体](../imgs/t2_tf_static.png)

图7 tf_echo 查询相机安装系相对 base_link


通过键盘控制使乌龟前进并转向，再次查询 `tf_echo odom camera_optical_frame`：

![运动后的 tf_echo](../imgs/t2_tf_moved.png)

图8 运动后 tf_echo 读数变化


此时 Translation 变为 `[-2.417, 1.027, 0.300]`，与静止时的 `[0.200, 0.000, 0.300]` 明显不同（Z 保持 0.300，因为车体仅在平面内运动）；而 `base_link → camera_link` 仍为 `[0.200, 0.000, 0.300]`。由此可知：**发生变化的是 `odom → base_link` 动态变换，传感器相对车体的安装位姿保持不变**。从 odom 到 camera_optical_frame 的链路依次为 `odom → base_link → camera_link → camera_optical_frame`：先由乌龟位姿确定车体的平面运动，再叠加相机的固定安装偏移，最后转换至光学系的轴向。车体运动仅影响链路首段，后两段静态变换不受影响。

最后使用 `view_frames.py` 导出 TF 树：

```bash
rosrun tf2_tools view_frames.py
```

生成的 `frames.pdf` 中，六个坐标系连通成一棵树，每个子节点仅有唯一父节点，无断开分支：

![TF 树 frames.pdf](../imgs/t2_frames.png)

图9 view_frames 生成的 TF 树


在当前目录生成 `frames.pdf` 与 `frames.gv` 后，将 `frames.pdf` 复制到提交包 Week3 根目录，作为提交材料保留。


### **2.3 任务 3：在 RViz 中对比参考系**

保持任务 2 的 TF 树正常发布，新开终端执行 `rosrun rviz rviz`。按任务书将 Global Options → Fixed Frame 设为 `odom`，添加 TF 显示项并勾选 Axes，再将该 TF 显示项的 Reference Frame 设为 `camera_link`。乌龟未移动时的初始状态如下：

![RViz Fixed Frame 为 odom](../imgs/t3_rviz_odom.png)

图10 Fixed Frame 设为 odom 时的初始状态


控制乌龟移动或转动后，`odom` 作为固定的世界参考系保持在原点，`base_link` 与 `camera_link` 相对 `odom` 改变位置：

![移动乌龟后的 RViz](../imgs/t3_rviz_odom_moved.png)

图11 移动乌龟后坐标系相对 odom 的变化


保持 TF 树与显示项不变，将 Fixed Frame 改为 `base_link`：

![RViz Fixed Frame 为 base_link](../imgs/t3_rviz_baselink.png)

图12 Fixed Frame 改为 base_link 时的显示


对比图 11 与图 12：以 `odom` 为参考系时，世界系固定于起点，车体位置改变；以 `base_link` 为参考系时，车体固定于原点，`odom` 及其他坐标系相对车体变化。可见 Fixed Frame 仅决定观察基准，同一段物理运动在两种基准下分别表现为车体运动与世界运动。

相机相对车体的安装关系不随 Fixed Frame 改变。`base_link → camera_link` 为静态 TF，对应相机的物理安装位姿，平移固定为 `(0.20, 0, 0.30)`，方向与车体一致。切换 Fixed Frame 只改变观察视角，不修改 TF 树中任何变换的数值，因此相机相对车体始终位于车头前方 0.20 m、上方 0.30 m 处。


### **2.4 任务 4：四轮仿真车与 rosbag 录制回放**


先终止 Turtlesim、键盘控制与 TF 发布进程，保留 roscore（后续关闭 Gazebo 时仍需保持运行）。

**准备场景与车模。** 基于 Gazebo 空世界编写 `worlds/week3.world`，其中 include 了 `ground_plane` 与 `sun`，并通过 `world_name` 重载。车模以 URDF 描述于 `urdf/week3_car.urdf`，参考 DT-mini 四轮布局：一个 `base_link` 底盘（尺寸 0.40×0.30×0.10 m）、四个 `continuous` 类型的轮关节（`front_left_joint`、`front_right_joint`、`rear_left_joint`、`rear_right_joint`）以及四个圆柱车轮。底盘与车轮均定义了 `<visual>`、`<collision>` 与 `<inertial>` 标签（底盘质量 5.0 kg、车轮各 0.5 kg，并配置惯性张量），以保证 Gazebo 中的质量与碰撞行为。

**接入键盘控制。** 采用 `gazebo_ros_skid_steer_drive` 四轮差速插件，将四个轮关节分别绑定到 `front_left_joint`、`front_right_joint`、`rear_left_joint`、`rear_right_joint`，订阅 `geometry_msgs/Twist` 类型的 `/cmd_vel`，输出 `/odom`，并开启 `publishOdomTF`。URDF 中插件配置的核心代码如下：

```xml
<gazebo>
  <plugin name="skid_steer_drive" filename="libgazebo_ros_skid_steer_drive.so">
    <bodyName>base_link</bodyName>
    <wheelFrontLeft>front_left_joint</wheelFrontLeft>
    <wheelFrontRight>front_right_joint</wheelFrontRight>
    <wheelRearLeft>rear_left_joint</wheelRearLeft>
    <wheelRearRight>rear_right_joint</wheelRearRight>
    <topicName>/cmd_vel</topicName>
    <odomTopicName>/odom</odomTopicName>
    <publishOdomTF>true</publishOdomTF>
    <robotBaseFrame>base_link</robotBaseFrame>
    <odometryFrame>odom</odometryFrame>
    <wheelSeparation>0.34</wheelSeparation>
    <wheelDiameter>0.20</wheelDiameter>
  </plugin>
</gazebo>
```

`publishOdomTF` 置为 `true` 后，插件发布 `odom → base_link` 变换，无需另写节点。将 `week3.world`、`week3_car.urdf` 与插件配置放入功能包对应目录后，用 launch 同时加载场景与车模：

```bash
roslaunch beginner_tutorials week3_gazebo.launch
```

Gazebo 中可见蓝色底盘与四个黑色车轮：

![Gazebo 四轮车](../imgs/t4_gazebo_car.png)

图13 Gazebo 中的四轮车模


新开终端启动键盘控制节点，向 `/cmd_vel` 发送速度指令：

```bash
rosrun teleop_twist_keyboard teleop_twist_keyboard.py
```

按 `i` 前进、`k` 停车、`,` 后退、`j`/`l` 转向、`q`/`z` 调速。车体在场景中完成前进、后退与转向，同时 `/odom` 持续更新，`/clock` 随仿真时间推进。

**录制运动。** 新开终端执行录包命令，记录控制与位姿相关的话题：

```bash
rosbag record -O week3_run /cmd_vel /odom /tf /tf_static
```

录制过程中实际控制车体运动，依次完成直行、转向与停车，随后以 Ctrl+C 终止录制。使用 `rosbag info` 核对录制结果：

![rosbag info](../imgs/t4_rosbag_info.png)

图14 rosbag info 核对录制话题


bag 时长 56.9 秒，包含 `/cmd_vel`（6 条，速度指令）、`/odom`（1139 条，里程计位姿）与 `/tf_static`（1 条，静态变换）。三者共同覆盖运动场景：控制指令、对应的位姿输出与静态安装关系。

**关闭 Gazebo，仅保留回放。** 终止 Gazebo、键盘控制与位姿发布进程，保留 roscore。先切换到仿真时间：

```bash
rosparam set /use_sim_time true
```

随后启动 RViz，Fixed Frame 设为 `odom`，添加 TF 显示项与订阅 `/odom` 的 Odometry 显示项，将 Keep 调至 100 以保留多帧轨迹。播放录制数据：

```bash
rosbag play --clock week3_run.bag
```

回放画面中，`base_link` 自原点开始移动，Odometry 显示一条历史轨迹箭头：

![RViz 回放](../imgs/t4_rviz_replay.png)

图15 关闭 Gazebo 后 RViz 回放轨迹


三个话题记录的内容分别为：`/cmd_vel` 存储键盘发出的速度指令，类型为 `geometry_msgs/Twist`，包含线速度与角速度，表示预期的运动方式；`/odom` 存储仿真计算的里程计位姿，类型为 `nav_msgs/Odometry`，表示车体的实际位置与朝向；`/tf_static` 存储坐标系之间的静态变换，对应相机、雷达与 IMU 相对车体的安装关系，用于串联各坐标系。回放时钟由 `rosbag play --clock` 发布的 `/clock` 提供：加入 `--clock` 参数后，rosbag 按录制时间戳向 `/clock` 发布仿真时间，配合 `/use_sim_time true`，RViz 按原始节奏逐帧回放，而非依据当前真实时间。因此关闭 Gazebo 后仍可复现录制时的运动过程。


## **3. 遇到的问题与解决方法**


### **问题 1：CMakeLists 未覆盖成功，报 No module named beginner_tutorials**


现象：运行服务端脚本时报 `ModuleNotFoundError: No module named 'beginner_tutorials'`，Python 无法找到生成的服务类型。

原因：初次修改 `CMakeLists.txt` 时采用局部追加方式，破坏了 `find_package(...)` 的括号结构，导致编译未能由 `AddTwoInts.srv` 生成 Python 模块。检查截图后发现，`CMakeLists.txt` 仍为 catkin 自动生成的原始模板，包含大量注释行，配置实际未生效。

解决方法：改为整份覆盖写入 `package.xml` 与 `CMakeLists.txt`（通过 heredoc 一次写入，避免结构错误）。覆盖后立即验证：用 `head -5 CMakeLists.txt` 确认文件开头无模板注释，用 `grep -n "add_service_files\|generate_messages"` 确认两行配置未被注释。确认无误后重新执行 `catkin_make`，并通过 `python3 -c "from beginner_tutorials.srv import AddTwoInts..."` 验证模块可导入。

结果：编译后输出 `OK 服务模块生成成功`，`rossrv show` 正常显示服务定义，服务端与客户端均运行成功。上述验证步骤写入报告，以避免配置未生效却被忽略的情况。


### **问题 2：新终端 rosrun 报 Command not found**


现象：在新开终端执行 `rosrun beginner_tutorials add_two_ints_server.py` 时，报 `rosrun: Command not found`。

原因：新终端未加载 ROS 环境变量。`source` 仅对当前终端有效，不会传递至后续新建的终端。每开新终端均需重新执行 `source /opt/ros/noetic/setup.bash`；运行自行编译的节点时，还需执行 `source ~/catkin_ws/devel/setup.bash`。

解决方法：在新终端先执行 `source /opt/ros/noetic/setup.bash`，运行自编译节点时补充 `source ~/catkin_ws/devel/setup.bash`，再执行 `rosrun`。已将这两条命令写入操作卡中每个"新终端"步骤的开头，保证完整复制即可生效。

结果：补充 source 后 `rosrun` 正常定位节点，服务端输出 `Service /add_two_ints is ready.`。此后每开新终端均先加载环境，未再出现该错误。


### **问题 3：Gazebo里四轮小车模型正常加载，但是键盘控制驱动不了小车**


现象：按键盘i/j/k/空格键等，小车没有反应。

原因：经过排查，发现是在重启时环境层的roscore被关闭了，导致键盘控制失效。

解决方法：重新操作环境层的终端，并保证全程不关，同时master也不能中断。

结果：重新开启终端之后，用相应键盘控制小车，小车正常移动。


### **问题 4：Global Status Error一直报错，导致在RViz的时候黄色闪屏**

现象：在按照任务书配置完之后一直在黄色闪屏。

原因：该软件提示没有TF数据，同时在终端进行错误排查的时候检测到bag中没有/tf。

解决方法：重录bag，并重新在终端中检查有TF，最后再进一步进行实施。

结果：重启RViz，发现没有黄色闪屏，屏幕中留下小车运动留下的轨迹。


## **4. 总结与心得**


通过本周实验，完成了 ROS 服务、TF 树、RViz 参考系对比、Gazebo 四轮车与 rosbag 录制回放四项任务，将 Week2 的发布订阅基础扩展到服务调用与坐标变换。

以下是我的学习心得和总结：


**1. 服务采用请求—响应模式，与话题的发布—订阅模式不同**


话题由发布方持续发送、订阅方持续接收，双方相互独立；服务由客户端发起一次请求，服务端计算后返回一次响应，成对出现。客户端通过 `wait_for_service` 等待服务就绪，经 `ServiceProxy` 获取 `sum`；服务端通过 `rospy.spin()` 在处理完一次请求后继续监听。


**2. srv 文件与 Python 服务类型的生成链路**


`AddTwoInts.srv` 以 `---` 分隔请求与响应，字段类型均为 `int64`。仅定义 srv 文件不足以在 Python 中使用，还需在 `package.xml` 中声明 `message_generation` 与 `message_runtime`，在 `CMakeLists.txt` 中添加 `add_service_files`、`generate_messages` 与 `catkin_install_python`；经 `catkin_make` 后方可执行 `from beginner_tutorials.srv import AddTwoInts`。链路中任一环节缺失均会导致导入失败。


**3. TF 树明确坐标系间的相对关系**


动态变换与静态变换需分开处理：`odom→base_link` 依据 Turtlesim 的 `/turtle1/pose` 实时更新，属于动态变换；传感器安装位姿通过 `static_transform_publisher` 发布一次后保持常驻，属于静态变换。分层处理后，车体运动不影响传感器相对车体的位置，可通过 `tf_echo` 校验。


**4. REP 103 相机光学坐标系**


安装系为 X 前、Y 左、Z 上，光学系为 Z 沿光轴向前、X 向图像右、Y 向图像下，两者轴向不同，需绕 X 轴与 Z 轴分别旋转 -90°。理解 `-1.5708` 即 -π/2 弧度后，两项旋转的含义明确。


**5. Fixed Frame 改变观察基准而非物理关系**


RViz 中 Fixed Frame 设为 odom 时观察到车体运动，设为 base_link 时车体固定于原点、世界坐标系相对运动。同一 TF 树、同一段运动，仅观察基准不同。相机相对车体的安装关系由静态 TF 确定，不会因观察系切换而改变，两张对比图直观体现了这一点。


**6. 插件串联键盘、Gazebo 与 RViz**


`skid_steer_drive` 插件接收 `/cmd_vel`、发布 `/odom` 并输出 TF，`teleop_twist_keyboard` 负责发送速度指令，`rosbag` 负责记录数据。关闭 Gazebo 后，依靠 `rosbag play --clock` 发布的 `/clock` 与 `/use_sim_time true`，RViz 可按原时间轴回放，相当于对仿真过程进行录制与重放。


**7. 多终端协调与主动验证是本周的主要收获**


本周的时间主要花费在多终端的核对与协调，以及处理各种报错上。

主要的错误类型：一是本周多个任务需同时占用终端，操作过程中容易混乱；二是受问题 1 的影响，在 Ubuntu 上操作时出现预料之外的报错，导致进程终止，需要关闭终端重新操作，耗费了不少时间。

具体的错误原因：其一为新终端未 source ROS 环境，导致 `rosrun` 无法定位节点；其二为配置采用局部追加方式被破坏，表面已修改而实际未生效。后者尤其值得注意：配置类文件应整份覆盖并当场验证，避免依赖局部修改。目前已形成修改配置后执行 grep 验证、编译后执行 import 验证的习惯，避免问题延后暴露。


本周实验从服务、TF 到仿真回放，形成从数据发送到坐标系理解、再到运动观察的完整链路。在 TF 部分，首次将 `odom→base_link→camera_link→camera_optical_frame` 串联为完整链路：相机图像要对应车体位置，需经过多层坐标系转换，每层均有固定的安装关系。这也是后续小车定位与导航的基础，坐标系未对齐将导致图像与位姿无法对应。

与 Week2 相比，本周错误更为隐蔽。Week2 的错误大多即时报错，本周 `CMakeLists.txt` 未生效却在编译通过、终端无异常的情况下持续存在，直至 Python 导入失败才暴露。这说明在 ROS 中"未报错"不等于"执行正确"，关键节点需主动验证：修改配置后检查文件内容、编译后测试模块导入、录制后核对 bag 信息。每步花费数秒即可避免后续连锁返工，这种边操作边核对的方式比事后排查更为高效。

从小乌龟在虚拟机上移动，到创建虚拟小车进行驾驶模拟，我切实体会到小车操作的不易：不仅要排除各种报错、必要时重新操作，还需要对自己设置的规则了如指掌。环境维护与不断解决报错，是我这三周学到的最多的东西。
