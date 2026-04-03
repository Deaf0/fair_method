from typing import List
from geometry import (
    Point, Polygon
)
                      

class HalfPlane:
    def __init__(self, point: Point, normal: Point):
        self.point = point
        self.normal = normal

    def is_inside(self, p: Point, eps: float = 1e-10) -> bool:
        return (p - self.point).dot(self.normal) >= -eps
    

def intersect(current_point: Point, next_point: Point, half_plane: HalfPlane, eps: float = 1e-10) -> Point:
    current_distance = (current_point - half_plane.point).dot(half_plane.normal)
    next_distance = (next_point - half_plane.point).dot(half_plane.normal)
    
    diff = current_distance - next_distance

    if abs(diff) < eps:
        if current_distance >= 0:
            return current_point
        else:
            return next_point
    
    t = current_distance / (current_distance - next_distance)

    point_x = current_point.x + t * (next_point.x - current_point.x)
    point_y = current_point.y + t * (next_point.y - current_point.y)
    return Point(point_x, point_y)


def clip_polygon(polygon: Polygon, half_plane: HalfPlane) -> Polygon:
    result = []
    points = list(polygon.vertices)

    for i in range(len(points)):
        curr_point = points[i] 
        next_point = points[(i + 1) % len(points)]

        inside_curr = half_plane.is_inside(curr_point)
        inside_next = half_plane.is_inside(next_point)

        if inside_next:
            if not inside_curr:
                result.append(intersect(curr_point, next_point, half_plane))
            result.append(next_point)

        elif inside_curr:
            result.append(intersect(curr_point, next_point, half_plane))
    
    if not result:
        return Polygon([])

    return Polygon(result)


def get_half_plane(center_i: Point, center_j: Point) -> HalfPlane:
    mid_point = (center_i + center_j) * 0.5
    normal = (center_i - center_j)
    
    return HalfPlane(mid_point, normal)


def get_voronoi_cell(M: Polygon, centers: List[Point], i: int) -> Polygon:
    cell = M

    for j, center_j in enumerate(centers):
        if j == i:
            continue

        half_plane = get_half_plane(centers[i], center_j)
        cell = clip_polygon(cell, half_plane)

    return cell

