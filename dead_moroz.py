import sys
import matplotlib.pyplot as plt

def read_points(filepath):
    with open(filepath) as f:
        lines = [line.strip() for line in f if line.strip()]
    if not lines:
        return []
    try:
        n = int(lines[0])
    except ValueError:
        return []
    points = []
    for line in lines[1:1 + n]:
        parts = line.split()
        if len(parts) >= 2:
            points.append((float(parts[0]), float(parts[1])))
    return points

def plot_points(points, title="Точки"):
    if not points:
        return
    xs, ys = zip(*points)
    plt.figure(figsize=(8, 6))
    plt.scatter(xs, ys, s=30, c='blue', edgecolors='black', linewidth=0.5)
    plt.gca().set_aspect('equal', adjustable='box')
    plt.title(title)
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.grid(True, linestyle='--', alpha=0.5)

    x_min, x_max = min(xs), max(xs)
    y_min, y_max = min(ys), max(ys)
    dx = (x_max - x_min) * 0.05 or 1
    dy = (y_max - y_min) * 0.05 or 1
    plt.xlim(x_min - dx, x_max + dx)
    plt.ylim(y_min - dy, y_max + dy)

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Использование: python dead_moroz.py файл1 [файл2 ...]")
        sys.exit(1)
    for fpath in sys.argv[1:]:
        pts = read_points(fpath)
        if pts:
            plot_points(pts, f"Файл: {fpath}")
        else:
            print(f"Не удалось прочитать точки из {fpath}")