# Week3 源码说明

## 环境

- 操作系统：Ubuntu 20.04.6 LTS
- ROS 版本：ROS Noetic
- 工作空间：catkin workspace（beginner_tutorials 功能包）

## 提交结构说明

顶层为 `code`、`doc`、`imgs` 三个文件夹平级，`frames.pdf` 按任务书放在 Week3 根目录。`code` 内部按任务书的功能目录组织，与 Ubuntu 中 catkin 包（`beginner_tutorials`）的目录一致，可直接整体复制进 `~/catkin_ws/src/beginner_tutorials/`，`rosrun` / `roslaunch` 即可找到。

## 源码清单

| 文件（code 内路径） | 说明 |
|---|---|
| `srv/AddTwoInts.srv` | 两整数求和的服务定义（`int64 a` / `int64 b` → `int64 sum`） |
| `scripts/add_two_ints_server.py` | 服务端，注册 `/add_two_ints`，收到请求后计算并返回结果 |
| `scripts/add_two_ints_client.py` | 客户端，命令行读入两个整数，调用服务并打印结果 |
| `scripts/pose_to_tf.py` | 订阅 `/turtle1/pose`，发布 `odom → base_link` 的动态 TF |
| `launch/week3_static_tf.launch` | 一条命令启动激光、IMU、相机的静态 TF |
| `launch/week3_gazebo.launch` | 加载四轮车模与 Gazebo 场景 |
| `urdf/week3_car.urdf` | 四轮车模型（底盘 + 四轮 + 四关节 + 惯性参数 + skid_steer 插件） |
| `worlds/week3.world` | Gazebo 空世界场景 |
| `bags/week3_run.bag` | 录制的运动数据（`/cmd_vel`、`/odom`、`/tf_static`） |
| `package.xml` | 包根目录，声明 `message_generation` / `message_runtime` 等依赖 |
| `CMakeLists.txt` | 包根目录，配置 `add_service_files` / `generate_messages` / `catkin_install_python` |

截图见 `imgs/` 文件夹（报告中用 `../imgs/` 相对路径引用），TF 树 `frames.pdf` 在 Week3 根目录，实验报告见 `doc/` 文件夹。

## 运行方式

ROS 的 Python 脚本需先赋予执行权限、加载环境：

```bash
source /opt/ros/noetic/setup.bash
source ~/catkin_ws/devel/setup.bash
chmod +x ~/catkin_ws/src/beginner_tutorials/scripts/*.py
```

服务：先起服务端，另一个终端跑客户端

```bash
rosrun beginner_tutorials add_two_ints_server.py
rosrun beginner_tutorials add_two_ints_client.py 3 5
```

TF 树：起 roscore 和 turtlesim，再跑姿态转 TF 节点，静态 TF 用 launch 一次启动

```bash
roscore
rosrun turtlesim turtlesim_node
rosrun beginner_tutorials pose_to_tf.py
roslaunch beginner_tutorials week3_static_tf.launch
```

四轮车仿真：用 launch 在 Gazebo 里生成车模，键盘控制后录包

```bash
roslaunch beginner_tutorials week3_gazebo.launch
rosrun teleop_twist_keyboard teleop_twist_keyboard.py
rosbag record -O week3_run /cmd_vel /odom /tf /tf_static
```

回放：关掉 Gazebo，把时钟切到仿真时间，再用 `rosbag play --clock`

```bash
rosparam set /use_sim_time true
rosbag play --clock week3_run.bag
```
