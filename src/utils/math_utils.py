"""
Math utility functions
"""
import math
from typing import Tuple

def distance(x1: float, y1: float, x2: float, y2: float) -> float:
    """Calculate distance between two points"""
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

def angle_between(x1: float, y1: float, x2: float, y2: float) -> float:
    """Calculate angle in degrees between two points"""
    return math.degrees(math.atan2(y2 - y1, x2 - x1))

def normalize_angle(angle: float) -> float:
    """Normalize angle to -180 to 180 range"""
    while angle > 180:
        angle -= 360
    while angle < -180:
        angle += 360
    return angle

def angle_difference(angle1: float, angle2: float) -> float:
    """Calculate shortest difference between two angles"""
    diff = angle2 - angle1
    return normalize_angle(diff)

def lerp(start: float, end: float, t: float) -> float:
    """Linear interpolation"""
    return start + (end - start) * t

def clamp(value: float, min_val: float, max_val: float) -> float:
    """Clamp value between min and max"""
    return max(min_val, min(max_val, value))

def move_towards(current: float, target: float, max_delta: float) -> float:
    """Move current value towards target by max_delta"""
    if abs(target - current) <= max_delta:
        return target
    return current + math.copysign(max_delta, target - current)

def point_in_circle(px: float, py: float, cx: float, cy: float, radius: float) -> bool:
    """Check if point (px, py) is inside circle at (cx, cy) with radius"""
    return distance(px, py, cx, cy) <= radius

def rotate_point(x: float, y: float, angle: float) -> Tuple[float, float]:
    """Rotate point around origin by angle (degrees)"""
    rad = math.radians(angle)
    cos_a = math.cos(rad)
    sin_a = math.sin(rad)
    return (x * cos_a - y * sin_a, x * sin_a + y * cos_a)
