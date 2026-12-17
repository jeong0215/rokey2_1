"""Default parameters and constants for turtle_coverage."""

# Grid / coverage
GRID_MIN = 0.5
GRID_MAX = 10.5
GRID_STEP = 0.5
VISIT_RADIUS = 0.20        # actual-path visit threshold
GOAL_TOLERANCE = 0.15      # waypoint arrival tolerance (<= VISIT_RADIUS)

# Turtle 1 control
LINEAR_SPEED = 1.0
ANGULAR_SPEED = 2.0
SLOW_DISTANCE = 0.5
SLOW_GAIN = 1.0
K_ANG = 4.0
K_LIN = 1.5
YAW_ALIGN_THRESHOLD = 0.25  # rad

# Safety / avoidance
SAFETY_DISTANCE = 0.90
CLEAR_DISTANCE = 1.10
COLLISION_DISTANCE = 0.50
WAIT_MAX_SEC = 3.0
AVOID_STEP_SEC = 1.0
AVOIDANCE_TIMEOUT_SEC = 10.0
STALL_SEC = 2.0

# Revisit
REVISIT_MAX_PASSES = 3

# Timing
CONTROL_RATE_HZ = 20.0
METRICS_PERIOD_SEC = 5.0
STARTUP_POSE_TIMEOUT_SEC = 10.0
SERVICE_WAIT_SEC = 10.0

# Bounds (wall safety margin)
BOUND_MIN = 0.5
BOUND_MAX = 10.5

# Turtle 2 (obstacle)
OBSTACLE_PATTERN = 'line'  # line | circle | figure8
OBSTACLE_LINEAR_SPEED = 1.0
OBSTACLE_ANGULAR_SPEED = 0.8
OBSTACLE_MIN_X = 1.0
OBSTACLE_MAX_X = 10.0
OBSTACLE_MIN_Y = 1.0
OBSTACLE_MAX_Y = 10.0
OBSTACLE_TURN_TOL = 0.15  # rad, heading completion tolerance

# Spawn
TURTLE2_SPAWN_X = 5.5
TURTLE2_SPAWN_Y = 5.5
TURTLE2_SPAWN_THETA = 0.0
