"""Launch turtlesim + obstacle controller + coverage controller."""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, TimerAction
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description() -> LaunchDescription:
    # Coverage controller parameters
    grid_min = LaunchConfiguration('grid_min')
    grid_max = LaunchConfiguration('grid_max')
    grid_step = LaunchConfiguration('grid_step')
    visit_radius = LaunchConfiguration('visit_radius')
    safety_distance = LaunchConfiguration('safety_distance')
    collision_distance = LaunchConfiguration('collision_distance')
    revisit_max_passes = LaunchConfiguration('revisit_max_passes')

    # Obstacle parameters
    obstacle_pattern = LaunchConfiguration('obstacle_pattern')
    obstacle_linear_speed = LaunchConfiguration('obstacle_linear_speed')
    obstacle_angular_speed = LaunchConfiguration('obstacle_angular_speed')

    return LaunchDescription([
        DeclareLaunchArgument('grid_min', default_value='0.5'),
        DeclareLaunchArgument('grid_max', default_value='10.5'),
        DeclareLaunchArgument('grid_step', default_value='0.5'),
        DeclareLaunchArgument('visit_radius', default_value='0.20'),
        DeclareLaunchArgument('safety_distance', default_value='0.90'),
        DeclareLaunchArgument('collision_distance', default_value='0.50'),
        DeclareLaunchArgument('revisit_max_passes', default_value='3'),
        DeclareLaunchArgument('obstacle_pattern', default_value='line'),
        DeclareLaunchArgument('obstacle_linear_speed', default_value='1.0'),
        DeclareLaunchArgument('obstacle_angular_speed', default_value='0.8'),

        Node(
            package='turtlesim',
            executable='turtlesim_node',
            name='sim',
            output='screen',
        ),

        # Start obstacle shortly after sim so /turtle2/cmd_vel is ready once spawned.
        TimerAction(
            period=1.0,
            actions=[
                Node(
                    package='turtle_coverage',
                    executable='obstacle_controller',
                    name='obstacle_controller',
                    output='screen',
                    parameters=[{
                        'pattern': obstacle_pattern,
                        'linear_speed': obstacle_linear_speed,
                        'angular_speed': obstacle_angular_speed,
                    }],
                ),
            ],
        ),

        # Coverage controller waits for services/poses; small delay keeps logs ordered.
        TimerAction(
            period=2.0,
            actions=[
                Node(
                    package='turtle_coverage',
                    executable='coverage_controller',
                    name='coverage_controller',
                    output='screen',
                    parameters=[{
                        'grid_min': grid_min,
                        'grid_max': grid_max,
                        'grid_step': grid_step,
                        'visit_radius': visit_radius,
                        'safety_distance': safety_distance,
                        'collision_distance': collision_distance,
                        'revisit_max_passes': revisit_max_passes,
                    }],
                ),
            ],
        ),
    ])
