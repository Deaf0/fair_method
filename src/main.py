from geometry import Point, Polygon, get_point_on_segment
from hausdorff import generate_samples
from solver import solve


def init_centers(polygon: Polygon, k: int):
    samples = generate_samples(polygon, k)
    return [get_point_on_segment(polygon, s) for s in samples]


if __name__ == "__main__":
    M = Polygon([
        Point(-1, -1),    
        Point(-2, 0),   
        Point(-1, 1.25),
        Point(-0.8, 0.5),    
        Point(0.3, 0.6),   
        Point(1, 1),  
        Point(2, 0),  
        Point(1, -1),   
        Point(0.7, -0.5),    
    ])

    centers = init_centers(M, 6)

    centers = solve(M, centers)

    print("Final centers:", centers)