from pathlib import Path
from PIL import Image, ImageDraw

WIDTH = 960
HEIGHT = 540
FOLDER = Path(__file__).resolve().parent
INPUT_FILE = FOLDER / "DS4.txt"
HULL_FILE = FOLDER / "DS4_hull.txt"
IMAGE_FILE = FOLDER / "DS4_hull.png"


def read_points(filename):
    points = []
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip():
                x, y = map(int, line.split())
                points.append((x, y))
    return points


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def convex_hull(points):
    unique_points = sorted(set(points))
    if len(unique_points) <= 1:
        return unique_points

    lower = []
    for point in unique_points:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], point) <= 0:
            lower.pop()
        lower.append(point)

    upper = []
    for point in reversed(unique_points):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], point) <= 0:
            upper.pop()
        upper.append(point)

    return lower[:-1] + upper[:-1]


def to_pixel(point):
    x, y = point
    return x, HEIGHT - 1 - y


def main():
    points = read_points(INPUT_FILE)
    hull = convex_hull(points)

    with open(HULL_FILE, "w", encoding="utf-8") as file:
        for x, y in hull:
            file.write(f"{x} {y}\n")

    image = Image.new("RGB", (WIDTH, HEIGHT), "white")
    for x, y in points:
        if 0 <= x < WIDTH and 0 <= y < HEIGHT:
            image.putpixel(to_pixel((x, y)), (0, 0, 0))

    draw = ImageDraw.Draw(image)
    if len(hull) >= 3:
        draw.line([to_pixel(point) for point in hull + [hull[0]]], fill="blue", width=2)
    elif len(hull) == 2:
        draw.line([to_pixel(point) for point in hull], fill="blue", width=2)
    elif len(hull) == 1:
        draw.point(to_pixel(hull[0]), fill="blue")

    image.save(IMAGE_FILE)
    image.show()
    print(f"Зчитано точок: {len(points)}")
    print(f"Вершин опуклої оболонки: {len(hull)}")
    print(f"Координати оболонки: {HULL_FILE.name}")
    print(f"Зображення: {IMAGE_FILE.name}")


if __name__ == "__main__":
    main()
