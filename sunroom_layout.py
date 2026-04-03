import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyArrowPatch
import matplotlib.patheffects as pe
import numpy as np

# ── Scale: 1 foot = 40 px (points in matplotlib figure space) ──────────────
SCALE = 40

def ft(feet, inches=0):
    return (feet + inches / 12) * SCALE

# ── Room dimensions: 13'4" wide × 18'0" deep ──────────────────────────────
RW = ft(13, 4)   # 160" → 533.3 pts
RD = ft(18, 0)   # 216" → 720 pts

fig_w = (RW + ft(5)) / SCALE   # figure width  in inches (extra margin)
fig_h = (RD + ft(7)) / SCALE   # figure height in inches
fig, ax = plt.subplots(figsize=(fig_w, fig_h), facecolor="#F5F0EB")
ax.set_facecolor("#F5F0EB")
ax.set_aspect("equal")
ax.axis("off")

# ── Origin: bottom-left corner of room ─────────────────────────────────────
OX, OY = ft(2), ft(2.5)

# ═══════════════════════════════════════════════════════════════════════════
# ROOM SHELL
# ═══════════════════════════════════════════════════════════════════════════
WALL = 8   # wall thickness in pts
room = patches.Rectangle((OX, OY), RW, RD,
                          linewidth=WALL, edgecolor="#2C2C2C",
                          facecolor="#EAF0E6", zorder=1)
ax.add_patch(room)

# ── Floor texture (light grid) ─────────────────────────────────────────────
for gx in np.arange(OX, OX + RW, ft(1)):
    ax.plot([gx, gx], [OY, OY + RD], color="#D4DDD0", lw=0.3, zorder=2)
for gy in np.arange(OY, OY + RD, ft(1)):
    ax.plot([OX, OX + RW], [gy, gy], color="#D4DDD0", lw=0.3, zorder=2)

# ═══════════════════════════════════════════════════════════════════════════
# WALLS  (windows + door openings)
# ═══════════════════════════════════════════════════════════════════════════

def draw_wall_segment(ax, x1, y1, x2, y2, thick=8):
    ax.plot([x1, x2], [y1, y2], color="#2C2C2C", lw=thick, solid_capstyle="butt", zorder=5)

def draw_window(ax, x, y, w, h, horizontal=True):
    """Draw a window (white fill, double pane lines)."""
    wr = patches.Rectangle((x, y), w, h,
                            linewidth=2, edgecolor="#4A90D9",
                            facecolor="#C8E6FA", zorder=6)
    ax.add_patch(wr)
    if horizontal:
        mid = x + w / 2
        ax.plot([mid, mid], [y, y + h], color="#4A90D9", lw=1, zorder=7)
    else:
        mid = y + h / 2
        ax.plot([x, x + w], [mid, mid], color="#4A90D9", lw=1, zorder=7)

def draw_sliding_door(ax, x, y, w, h):
    """Sliding glass door – two panels with arrow."""
    dr = patches.Rectangle((x, y), w, h,
                            linewidth=2, edgecolor="#2C7BB6",
                            facecolor="#A8D5F5", zorder=6)
    ax.add_patch(dr)
    mid = x + w / 2
    ax.plot([mid, mid], [y, y + h], color="#2C7BB6", lw=2, zorder=7)
    # slide arrows
    ax.annotate("", xy=(x + 4, y + h / 2), xytext=(mid - 4, y + h / 2),
                arrowprops=dict(arrowstyle="->", color="#2C7BB6", lw=1.2), zorder=8)
    ax.annotate("", xy=(x + w - 4, y + h / 2), xytext=(mid + 4, y + h / 2),
                arrowprops=dict(arrowstyle="->", color="#2C7BB6", lw=1.2), zorder=8)

# ── NORTH wall (top) – large picture windows ──────────────────────────────
# Two big windows flanking center gap
WIN_H = 7   # wall-height representation in pts units
# left window  ~4' wide
draw_window(ax, OX + ft(1), OY + RD - WIN_H, ft(4), WIN_H)
# right window ~4' wide
draw_window(ax, OX + RW - ft(5), OY + RD - WIN_H, ft(4), WIN_H)

# ── SOUTH wall (bottom) – kitchen entrance opening ~3'6" ──────────────────
# Opening at center-right (toward kitchen)
DOOR_W = ft(3, 6)
door_x = OX + RW / 2 - DOOR_W / 2
# Draw solid wall sections on either side of opening
draw_wall_segment(ax, OX, OY, door_x, OY, thick=WALL)
draw_wall_segment(ax, door_x + DOOR_W, OY, OX + RW, OY, thick=WALL)
ax.text((OX + door_x / 2 + OX) / 2, OY - ft(0.7),
        "← Kitchen", fontsize=7, color="#555", ha="center")

# ── EAST wall (right) – windows ───────────────────────────────────────────
draw_window(ax, OX + RW - WIN_H, OY + ft(3), WIN_H, ft(5), horizontal=False)

# ── WEST wall (left) – windows ────────────────────────────────────────────
draw_window(ax, OX, OY + ft(3), WIN_H, ft(5), horizontal=False)

# ── NORTH-CENTER – sliding glass door to deck ─────────────────────────────
SGD_W = ft(6)
sgd_x = OX + RW / 2 - SGD_W / 2
draw_sliding_door(ax, sgd_x, OY + RD - WIN_H, SGD_W, WIN_H)
ax.text(OX + RW / 2, OY + RD + ft(0.4),
        "DECK  →", fontsize=7.5, color="#2C7BB6",
        ha="center", fontweight="bold")

# ═══════════════════════════════════════════════════════════════════════════
# FURNITURE  (all dims in feet unless noted)
# ═══════════════════════════════════════════════════════════════════════════

def furniture_rect(ax, x, y, w, h, color, label, sublabel="",
                   alpha=0.88, lw=1.8, text_color="#FFFFFF",
                   fontsize=8.5, corner_r=4):
    """Draw rounded furniture rectangle with label."""
    fancy = patches.FancyBboxPatch((x, y), w, h,
                                   boxstyle=f"round,pad=0,rounding_size={corner_r}",
                                   linewidth=lw, edgecolor="#333",
                                   facecolor=color, alpha=alpha, zorder=10)
    ax.add_patch(fancy)
    cx, cy = x + w / 2, y + h / 2
    ax.text(cx, cy + (ft(0.18) if sublabel else 0), label,
            ha="center", va="center", fontsize=fontsize,
            color=text_color, fontweight="bold", zorder=11)
    if sublabel:
        ax.text(cx, cy - ft(0.22), sublabel,
                ha="center", va="center", fontsize=6.5,
                color=text_color, zorder=11)

def chair_circle(ax, cx, cy, r, color="#D4A77A"):
    c = plt.Circle((cx, cy), r, color=color, ec="#555", lw=1.2, zorder=10)
    ax.add_patch(c)

# ─── TOSCANA DINING TABLE  38" × 84"  (3'2" × 7')  ─────────────────────
# Centered east-west, placed toward NORTH half of room (near deck doors)
TDT_W = ft(3, 2)   # 38"
TDT_D = ft(7, 0)   # 84"
TDT_X = OX + (RW - TDT_W) / 2       # centered east-west
TDT_Y = OY + ft(9, 0)               # upper zone near deck door
furniture_rect(ax, TDT_X, TDT_Y, TDT_W, TDT_D,
               color="#8B5E3C",
               label="TOSCANA",
               sublabel='Dining Table  38"×84"',
               text_color="#FFF8F0", fontsize=8)

# ─── DINING CHAIRS  × 6  (18"×20" each) ────────────────────────────────
CH_W = ft(1, 6)   # 18"
CH_D = ft(1, 8)   # 20"
GAP  = ft(0.4)

chair_color = "#C8956C"

# Long sides: 3 chairs per side
for i in range(3):
    offset_y = TDT_Y + ft(0.5) + i * (CH_D + ft(0.55))
    # West side chairs
    furniture_rect(ax, TDT_X - CH_W - GAP, offset_y, CH_W, CH_D,
                   color=chair_color, label="", sublabel="",
                   alpha=0.9, lw=1.2, fontsize=6)
    # East side chairs
    furniture_rect(ax, TDT_X + TDT_W + GAP, offset_y, CH_W, CH_D,
                   color=chair_color, label="", sublabel="",
                   alpha=0.9, lw=1.2, fontsize=6)
# Head chairs
furniture_rect(ax, TDT_X + (TDT_W - CH_W) / 2,
               TDT_Y - CH_D - GAP, CH_W, CH_D,
               color=chair_color, label="", alpha=0.9, lw=1.2)
furniture_rect(ax, TDT_X + (TDT_W - CH_W) / 2,
               TDT_Y + TDT_D + GAP, CH_W, CH_D,
               color=chair_color, label="", alpha=0.9, lw=1.2)

# Chair labels
ax.text(TDT_X - CH_W - GAP + CH_W / 2,
        TDT_Y + TDT_D / 2,
        "Chairs\n×3", ha="center", va="center",
        fontsize=6.5, color="#3B1F0A", zorder=12,
        rotation=90)
ax.text(TDT_X + TDT_W + GAP + CH_W / 2,
        TDT_Y + TDT_D / 2,
        "Chairs\n×3", ha="center", va="center",
        fontsize=6.5, color="#3B1F0A", zorder=12,
        rotation=90)

# ─── TOSCANA BUFFET  18"×60"  along WEST wall ───────────────────────────
BUF_W = ft(1, 6)   # 18" deep
BUF_L = ft(5, 0)   # 60" long
BUF_X = OX + WIN_H + ft(0.3)        # just inside west window trim
BUF_Y = OY + ft(3, 0)               # lower-center zone
furniture_rect(ax, BUF_X, BUF_Y, BUF_W, BUF_L,
               color="#6B4226",
               label="TOSCANA",
               sublabel='Buffet  18"×60"',
               text_color="#FFF8F0", fontsize=7.5)

# Decor items on buffet
ax.text(BUF_X + BUF_W / 2, BUF_Y + BUF_L + ft(0.4),
        "[ decor ]", ha="center", fontsize=7, color="#556B2F", zorder=12)

# ─── AREA RUG  8'×10' under table ───────────────────────────────────────
RUG_W = ft(8)
RUG_H = ft(10)
RUG_X = OX + (RW - RUG_W) / 2
RUG_Y = TDT_Y - ft(1.3)
rug = patches.Rectangle((RUG_X, RUG_Y), RUG_W, RUG_H,
                         linewidth=1.5, edgecolor="#8B7355",
                         facecolor="#D4C5A9", alpha=0.35,
                         linestyle="--", zorder=9)
ax.add_patch(rug)
ax.text(RUG_X + RUG_W / 2, RUG_Y + ft(0.5),
        "Area Rug  8'×10'", ha="center", fontsize=6.5,
        color="#6B5B3E", zorder=12, style="italic")

# ─── ACCENT SEATING ZONE (south zone) ──────────────────────────────────
# Two floral arm chairs as shown in photos
AC_W = ft(2, 4)   # 28"
AC_D = ft(2, 4)

# Chair A – east
furniture_rect(ax, OX + RW - ft(3, 6), OY + ft(1, 2), AC_W, AC_D,
               color="#A8B89A", label="Accent\nChair", fontsize=7)
# Chair B – center-east
furniture_rect(ax, OX + RW - ft(6, 4), OY + ft(1, 2), AC_W, AC_D,
               color="#A8B89A", label="Accent\nChair", fontsize=7)

# ─── CONSOLE / PLANT STAND at NE corner ─────────────────────────────────
furniture_rect(ax, OX + RW - ft(2, 6), OY + RD - ft(3),
               ft(1, 6), ft(2),
               color="#7A9E7E", label="Plant\nStand", fontsize=6.5)

# ═══════════════════════════════════════════════════════════════════════════
# DIMENSION ANNOTATIONS
# ═══════════════════════════════════════════════════════════════════════════

def dim_line(ax, x1, y1, x2, y2, label, offset=ft(0.55), fontsize=7.5):
    """Draw a dimension line with arrowheads and label."""
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="<->", color="#444", lw=1.2))
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    # perpendicular nudge
    if abs(x2 - x1) > abs(y2 - y1):
        ax.text(mx, my + offset, label, ha="center", va="bottom",
                fontsize=fontsize, color="#333",
                bbox=dict(fc="white", ec="none", pad=1))
    else:
        ax.text(mx + offset, my, label, ha="left", va="center",
                fontsize=fontsize, color="#333",
                bbox=dict(fc="white", ec="none", pad=1))

# Room width
dim_line(ax, OX, OY - ft(1.2), OX + RW, OY - ft(1.2),
         "13'4\"  Room Width")
# Room depth
dim_line(ax, OX + RW + ft(1.1), OY, OX + RW + ft(1.1), OY + RD,
         "18'0\"  Room Depth", offset=ft(0.4))

# Table dims
dim_line(ax, TDT_X, TDT_Y - ft(0.7), TDT_X + TDT_W, TDT_Y - ft(0.7),
         '38"', offset=ft(0.3))
dim_line(ax, TDT_X + TDT_W + ft(3.2), TDT_Y,
         TDT_X + TDT_W + ft(3.2), TDT_Y + TDT_D,
         '84"', offset=ft(0.3))

# Buffet dims
dim_line(ax, BUF_X, BUF_Y - ft(0.65), BUF_X + BUF_W, BUF_Y - ft(0.65),
         '18"', offset=ft(0.25))
dim_line(ax, BUF_X - ft(1.0), BUF_Y, BUF_X - ft(1.0), BUF_Y + BUF_L,
         '60"', offset=ft(0.25))

# ═══════════════════════════════════════════════════════════════════════════
# COMPASS ROSE
# ═══════════════════════════════════════════════════════════════════════════
cx_c, cy_c = OX + RW + ft(3.0), OY + ft(1.5)
r = ft(0.8)
ax.annotate("N", xy=(cx_c, cy_c + r * 1.3), fontsize=10,
            ha="center", va="center", fontweight="bold", color="#2C2C2C")
for ang, lbl in [(0, "E"), (180, "W"), (270, "S")]:
    rad = np.radians(ang)
    ax.text(cx_c + r * 1.3 * np.sin(rad),
            cy_c + r * 1.3 * np.cos(rad),
            lbl, ha="center", va="center", fontsize=8, color="#555")
circle = plt.Circle((cx_c, cy_c), r, color="none", ec="#555", lw=1)
ax.add_patch(circle)
ax.annotate("", xy=(cx_c, cy_c + r), xytext=(cx_c, cy_c),
            arrowprops=dict(arrowstyle="->", color="#C0392B", lw=2))

# ═══════════════════════════════════════════════════════════════════════════
# LEGEND
# ═══════════════════════════════════════════════════════════════════════════
legend_items = [
    ("#8B5E3C", "Toscana Dining Table  38\"×84\""),
    ("#C8956C", "Dining Chairs (×8 total)"),
    ("#6B4226", "Toscana Buffet  18\"×60\""),
    ("#A8B89A", "Accent Chairs (existing)"),
    ("#4A90D9", "Windows / Sliding Glass Door"),
    ("#D4C5A9", "Area Rug  8'×10'  (dashed)"),
]
leg_x, leg_y = OX, OY - ft(3.5)
ax.text(leg_x, leg_y + ft(0.6), "LEGEND", fontsize=9,
        fontweight="bold", color="#2C2C2C")
for i, (clr, lbl) in enumerate(legend_items):
    bx = leg_x + (i % 3) * ft(4.6)
    by = leg_y - (i // 3) * ft(0.75)
    sq = patches.Rectangle((bx, by), ft(0.4), ft(0.35),
                            color=clr, ec="#333", lw=0.8, zorder=12)
    ax.add_patch(sq)
    ax.text(bx + ft(0.55), by + ft(0.18), lbl,
            fontsize=6.8, color="#333", va="center")

# ═══════════════════════════════════════════════════════════════════════════
# TITLE
# ═══════════════════════════════════════════════════════════════════════════
ax.set_title(
    "SUNROOM FURNITURE LAYOUT\n"
    "Toscana Dining Collection  ·  13'4\" × 18'0\"  ·  North of Kitchen → Deck",
    fontsize=13, fontweight="bold", color="#2C2C2C", pad=14,
    loc="center"
)

ax.set_xlim(OX - ft(2.5), OX + RW + ft(5.5))
ax.set_ylim(OY - ft(5.2), OY + RD + ft(2.5))

plt.tight_layout()
plt.savefig("/home/user/Code-Examples/sunroom_layout.png",
            dpi=180, bbox_inches="tight",
            facecolor=fig.get_facecolor())
print("Saved: sunroom_layout.png")
