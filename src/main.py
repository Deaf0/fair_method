from geometry import Point, Polygon, get_point_on_segment
from hausdorff import generate_samples
from solver import solve


def init_centers(polygon: Polygon, k: int):
    samples = generate_samples(polygon, k)
    return [get_point_on_segment(polygon, s) for s in samples]


if __name__ == "__main__":
    M = Polygon([
    Point(0, 0), Point(10, 0), Point(10, 10), Point(0, 10), 
    Point(0, 6),   
    Point(8, 6),   
    Point(8, 4),   
    Point(0, 4),   
    Point(0, 0)        
])

    centers = init_centers(M, 16)

    centers = solve(M, centers)

    print("Final centers:", centers)