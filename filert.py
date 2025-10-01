import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.path import Path

def draw_hugging_people():
    fig, ax = plt.subplots()

    # Define colors
    man_color = (0, 0, 1)  # Blue
    woman_color = (1, 0, 0)  # Red
    face_color = (1, 0.875, 0.741)  # Peach
    hair_color = (0, 0, 0)  # Black

    # Man's body
    man_body_path = Path([(0.2, 0.2), (0.3, 0.6), (0.5, 0.6), (0.4, 0.2)],
                         [Path.MOVETO, Path.LINETO, Path.LINETO, Path.LINETO])
    man_body_patch = patches.PathPatch(man_body_path, facecolor=man_color, edgecolor='black')
    ax.add_patch(man_body_patch)

    # Woman's body
    woman_body_path = Path([(0.5, 0.2), (0.6, 0.6), (0.8, 0.6), (0.7, 0.2)],
                           [Path.MOVETO, Path.LINETO, Path.LINETO, Path.LINETO])
    woman_body_patch = patches.PathPatch(woman_body_path, facecolor=woman_color, edgecolor='black')
    ax.add_patch(woman_body_patch)

    # Man's head
    man_head = patches.Circle((0.35, 0.75), 0.1, facecolor=face_color, edgecolor=hair_color)
    ax.add_patch(man_head)

    # Woman's head
    woman_head = patches.Circle((0.65, 0.75), 0.1, facecolor=face_color, edgecolor=hair_color)
    ax.add_patch(woman_head)

    # Man's hair
    man_hair_path = Path([(0.25, 0.75), (0.35, 0.85), (0.45, 0.75)],
                         [Path.MOVETO, Path.CURVE3, Path.CURVE3])
    man_hair_patch = patches.PathPatch(man_hair_path, edgecolor=hair_color, lw=2)
    ax.add_patch(man_hair_patch)

    # Woman's hair
    woman_hair_path = Path([(0.55, 0.75), (0.65, 0.85), (0.75, 0.75)],
                           [Path.MOVETO, Path.CURVE3, Path.CURVE3])
    woman_hair_patch = patches.PathPatch(woman_hair_path, edgecolor=hair_color, lw=2)
    ax.add_patch(woman_hair_patch)

    # Arms (simplified as lines)
    ax.plot([0.35, 0.65], [0.6, 0.6], color=face_color, lw=6)  # Man's arm
    ax.plot([0.65, 0.35], [0.6, 0.6], color=face_color, lw=6)  # Woman's arm

    # Legs (simplified as rectangles)
    ax.add_patch(patches.Rectangle((0.25, 0.1), 0.1, 0.2, facecolor=man_color, edgecolor='black'))
    ax.add_patch(patches.Rectangle((0.65, 0.1), 0.1, 0.2, facecolor=woman_color, edgecolor='black'))

    # Setting the aspect of the plot to be equal
    ax.set_aspect('equal')

    # Remove axes
    plt.axis('off')

    # Show plot
    plt.show()

if __name__ == "__main__":
    draw_hugging_people()
