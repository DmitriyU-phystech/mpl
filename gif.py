import sys
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

def read_frames(filepath):
    """Возвращает список кадров: каждый кадр — (x, y) массивы."""
    with open(filepath) as f:
        lines = [line.strip() for line in f if line.strip()]

    frames = []
    for i in range(0, len(lines) - 1, 2):
        x_line = lines[i].split()
        y_line = lines[i+1].split()
        if not x_line or not y_line:
            continue
        x = np.array([float(v) for v in x_line])
        y = np.array([float(v) for v in y_line])
        if len(x) != len(y):
            raise ValueError(f"Несовпадение длин в кадре {(i//2)+1}")
        frames.append((x, y))
    return frames

def create_gif(frames, output_gif="process.gif"):
    if not frames:
        print("Нет кадров для анимации.")
        return

    # Глобальные пределы по всем кадрам
    all_x = np.concatenate([f[0] for f in frames])
    all_y = np.concatenate([f[1] for f in frames])
    x_min, x_max = all_x.min(), all_x.max()
    y_min, y_max = all_y.min(), all_y.max()

    # Отступы 5%, чтобы точки не прилипали к краям
    dx = (x_max - x_min) * 0.05 or 1.0
    dy = (y_max - y_min) * 0.05 or 1.0
    xlim = (x_min - dx, x_max + dx)
    ylim = (y_min - dy, y_max + dy)

    fig, ax = plt.subplots(figsize=(8, 6))
    ax.set_xlim(xlim)
    ax.set_ylim(ylim)
    ax.set_aspect('equal', adjustable='box')   # чтобы геометрия не искажалась
    ax.grid(True, linestyle='--', alpha=0.6)   # читаемая сетка
    ax.set_xlabel('X')
    ax.set_ylabel('Y')

    # Функция отрисовки одного кадра
    def animate(i):
        ax.clear()
        x, y = frames[i]
        ax.plot(x, y, 'o-', markersize=4, linewidth=1.2, color='blue')  # точки с линией
        ax.set_xlim(xlim)
        ax.set_ylim(ylim)
        ax.set_aspect('equal', adjustable='box')
        ax.grid(True, linestyle='--', alpha=0.6)
        ax.set_xlabel('X')
        ax.set_ylabel('Y')
        ax.set_title(f'Кадр {i+1} / {len(frames)}', fontsize=14)
        return ax,

    ani = animation.FuncAnimation(
        fig, animate, frames=len(frames), interval=500, blit=False, repeat=True
    )

    # Сохранение в GIF (требуется pillow)
    ani.save(output_gif, writer='pillow', fps=2)
    plt.close(fig)
    print(f"Готово! GIF сохранён: {output_gif}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Использование: python process_to_gif.py <файл_с_данными>")
        sys.exit(1)
    filepath = sys.argv[1]
    frames = read_frames(filepath)
    print(f"Прочитано кадров: {len(frames)}")
    create_gif(frames, output_gif="process.gif")