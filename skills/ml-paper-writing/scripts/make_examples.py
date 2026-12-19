#!/usr/bin/env python3
"""Draw the bad / good example pairs of references/figure-rules.md into assets/ (matplotlib only; all data are synthetic).

    python3 scripts/make_examples.py"""
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle

OUT = Path(__file__).resolve().parents[1] / 'assets'
OUT.mkdir(exist_ok=True)
plt.rcParams.update({'font.family': 'sans-serif', 'font.sans-serif': ['Arial', 'Helvetica', 'Liberation Sans', 'DejaVu Sans'],
                     'axes.unicode_minus': False})
BLUE, ORANGE, GRAY = '#1F4E9E', '#E8743B', '#9AA0A6'
rng = np.random.default_rng(3)
X = np.linspace(0, 100, 26)
OURS = 30 + 41.2 * (1 - np.exp(-X / 24)) + rng.normal(0, 0.7, X.size)
BASE = 28 + 30.1 * (1 - np.exp(-X / 30)) + rng.normal(0, 0.7, X.size)


def pair(name, left, right, size=(9.0, 3.5), ratio=(1, 1)):
    """Two panels with a plain heading each: what to avoid on the left, what to do on the right."""
    fig = plt.figure(figsize=size, facecolor='white')
    sub = fig.subfigures(1, 2, width_ratios=ratio, wspace=0.03)
    for f, draw, head, col in ((sub[0], left, 'Avoid', '#B3261E'), (sub[1], right, 'Prefer', '#1B6E3C')):
        f.text(0.02, 0.97, head, color=col, fontsize=12, va='top')
        draw(f)
    fig.savefig(OUT / f'{name}.png', dpi=170, facecolor='white')
    plt.close(fig)
    print('wrote', OUT / f'{name}.png')


# 1. text size, ticks, grid, legend
def plot_bad(f):
    ax = f.add_axes([0.10, 0.13, 0.84, 0.70])
    ax.plot(X, BASE, color=ORANGE, lw=1); ax.plot(X, OURS, color=BLUE, lw=1)
    lo, hi = min(BASE.min(), OURS.min()), max(BASE.max(), OURS.max())
    ax.set_yticks(np.linspace(lo, hi, 4)); ax.set_yticklabels([f'{v:.1f}' for v in np.linspace(lo, hi, 4)])
    ax.tick_params(labelsize=4.5, width=0.4, length=2)
    ax.set_xlabel('training updates (thousands)', fontsize=4.5); ax.set_ylabel('accuracy', fontsize=4.5)
    ax.legend(['baseline', 'ours'], fontsize=4.5, loc='lower right')


def plot_good(f):
    ax = f.add_axes([0.14, 0.18, 0.80, 0.65])
    ax.plot(X, BASE, color=ORANGE, lw=1.8, marker='s', ms=3.5, markevery=5); ax.plot(X, OURS, color=BLUE, lw=2, marker='o', ms=4, markevery=5)
    ax.set_ylim(20, 80); ax.set_yticks([20, 40, 60, 80]); ax.set_xticks([0, 25, 50, 75, 100]); ax.set_xlim(0, 100)
    ax.grid(ls=(0, (3, 3)), color='#D5D8DC', lw=0.7); ax.set_axisbelow(True)
    ax.spines[['top', 'right']].set_visible(False); ax.tick_params(labelsize=9.5)
    ax.set_xlabel('training updates (thousands)', fontsize=10); ax.set_ylabel('accuracy (%)', fontsize=10)
    ax.text(60, 73.5, 'ours', color=BLUE, fontsize=10.5); ax.text(60, 45.5, 'baseline', color=ORANGE, fontsize=10.5)


pair('plot-text-and-ticks', plot_bad, plot_good)


# 2. diagram look
def canvas(f, rect=(0.02, 0.03, 0.96, 0.82), xlim=(0, 10), ylim=(0, 6)):
    ax = f.add_axes(rect); ax.set_xlim(*xlim); ax.set_ylim(*ylim); ax.axis('off')
    return ax


def box(ax, x, y, w, h, text, fc, ec, lw, size, color='black', weight='normal', r=0.12):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad=0,rounding_size={r}', fc=fc, ec=ec, lw=lw))
    ax.text(x + w / 2, y + h / 2, text, ha='center', va='center', fontsize=size, color=color, weight=weight)


def arrow(ax, a, b, color, lw, size):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=size, color=color, lw=lw, shrinkA=0, shrinkB=0))


def diagram_bad(f):
    ax = canvas(f)
    for x, t in ((0.1, 'INPUT\nTEXT'), (3.9, 'ENCODER\nMODULE'), (7.7, 'LATENT\nCODE')):
        ax.add_patch(FancyBboxPatch((x + 0.08, 1.85), 2.1, 2.4, boxstyle='round,pad=0,rounding_size=0.45', fc='#E3E5E8', ec='none'))
        box(ax, x, 1.95, 2.1, 2.4, t, '#F7F8FA', '#C9CED4', 1.0, 7, '#8A9099', 'bold', 0.45)
    for x in (2.35, 6.15):
        arrow(ax, (x, 3.15), (x + 1.4, 3.15), '#B9BEC5', 3.2, 22)


def diagram_good(f):
    ax = canvas(f)
    box(ax, 0.3, 2.2, 2.5, 1.5, 'input text', '#FFFFFF', 'black', 0.9, 11.5)
    box(ax, 3.75, 2.2, 2.5, 1.5, 'encoder', BLUE, 'black', 0.9, 11.5, 'white')
    box(ax, 7.2, 2.2, 2.5, 1.5, 'latent code', '#DCE6F5', 'black', 0.9, 11.5)
    arrow(ax, (2.8, 2.95), (3.75, 2.95), 'black', 1.1, 13); arrow(ax, (6.25, 2.95), (7.2, 2.95), 'black', 1.1, 13)


pair('diagram-look', diagram_bad, diagram_good, (9.0, 2.7))


# 3. one idea per figure
def idea_bad(f):
    ax = canvas(f, ylim=(0, 7))
    cols = ['#CFE3F7', '#FBE0D1', '#DDEFD9', '#F4E6B8', '#E7DAF2', '#F6D3DE']
    names = ['tokenizer', 'embed', 'block ×6', 'norm', 'pool', 'proj', 'aux head', 'codebook', 'EMA', 'loss A', 'loss B', 'mask', 'prior',
             'sampler', 'decoder', 'cross-attn', 'cache', 'output']
    for i, n in enumerate(names):
        r, c = divmod(i, 6); x, y = 0.1 + c * 1.66, 5.2 - r * 2.2
        box(ax, x, y, 1.35, 0.95, n, cols[(i * 5 + r) % 6], '#777777', 0.6, 5.5)
        if c < 5: arrow(ax, (x + 1.35, y + 0.48), (x + 1.66, y + 0.48), '#777777', 0.6, 5)
        if r < 2 and i % 2 == 0: arrow(ax, (x + 0.7, y), (x + 0.7, y - 1.25), '#777777', 0.6, 5)
    ax.text(5, 0.05, 'Figure 2: Overview of our framework.', ha='center', fontsize=6)


def idea_good(f):
    ax = canvas(f, ylim=(0, 7))
    for x, t, n, fc in ((0.2, 'before: one code for the text', 1, '#F3F5F9'), (5.25, 'ours: one code per sentence', 3, '#DCE6F5')):
        ax.add_patch(Rectangle((x, 0.5), 4.6, 5.9, fc=fc, ec='none')); ax.text(x + 2.3, 5.85, t, ha='center', fontsize=9.5)
        for k in range(3): box(ax, x + 0.3 + k * 1.4, 1.0, 1.2, 1.0, f's{k + 1}', 'white', 'black', 0.8, 10)
        if n == 1:
            box(ax, x + 1.55, 3.6, 1.5, 1.0, 'code', ORANGE, 'black', 0.8, 10, 'white')
            for k in range(3): arrow(ax, (x + 0.9 + k * 1.4, 2.0), (x + 2.0 + k * 0.3, 3.6), 'black', 0.9, 10)
        else:
            for k in range(3):
                box(ax, x + 0.3 + k * 1.4, 3.6, 1.2, 1.0, f'c{k + 1}', BLUE, 'black', 0.8, 10, 'white')
                arrow(ax, (x + 0.9 + k * 1.4, 2.0), (x + 0.9 + k * 1.4, 3.6), 'black', 0.9, 10)


pair('one-idea', idea_bad, idea_good, (9.0, 3.3))


# 4. tables
ROWS = [('GPT-style', '83.27', '41.9'), ('masked model', '78.10', '33.5'), ('ours', '86.42', '47.2')]


def table_bad(f):
    ax = canvas(f, xlim=(0, 10), ylim=(0, 5))
    xs, ys = [0.4, 4.2, 6.9, 9.6], [0.5, 1.5, 2.5, 3.5, 4.5]
    for x in xs: ax.plot([x, x], [ys[0], ys[-1]], color='black', lw=0.9)
    for y in ys: ax.plot([xs[0], xs[-1]], [y, y], color='black', lw=0.9)
    for r, row in enumerate([('Method', 'Task A', 'Task B')] + ROWS):
        for c, t in enumerate(row): ax.text((xs[c] + xs[c + 1]) / 2, ys[-1] - r - 0.5, t, ha='center', va='center', fontsize=9.5, weight='bold' if r == 0 else 'normal')


def table_good(f):
    ax = canvas(f, xlim=(0, 10), ylim=(0, 5))
    for y, lw in ((4.5, 1.4), (3.5, 0.7), (0.5, 1.4)): ax.plot([0.4, 9.6], [y, y], color='black', lw=lw)
    for r, row in enumerate([('method', 'task A (%)', 'task B (%)')] + [(a, f'{float(b):.1f}', c) for a, b, c in ROWS]):
        y = 4.0 - r
        if r == 3: ax.add_patch(Rectangle((0.4, 0.55), 9.2, 0.92, fc='#DCE6F5', ec='none', zorder=0))
        ax.text(0.6, y, row[0], va='center', fontsize=10.5)
        for x, t in ((6.6, row[1]), (9.4, row[2])): ax.text(x, y, t, ha='right', va='center', fontsize=10.5)


pair('tables', table_bad, table_good, (9.0, 2.6))


# 5. the one line that matters, and honest axes
def focus_bad(f):
    ax = f.add_axes([0.14, 0.18, 0.80, 0.65])
    for k, c in enumerate(['#d62728', '#2ca02c', '#ff7f0e', '#9467bd', '#8c564b', '#e377c2']):
        ax.plot(X, 50 + 4 * k * 0.6 + (8 + k) * (1 - np.exp(-X / (15 + 4 * k))) + rng.normal(0, 0.25, X.size), color=c, lw=1.6, label=f'run {k + 1}')
    ax.legend(fontsize=7, ncol=2, loc='lower right'); ax.tick_params(labelsize=9); ax.set_xlabel('updates (thousands)', fontsize=10); ax.set_ylabel('accuracy', fontsize=10)


def focus_good(f):
    ax = f.add_axes([0.14, 0.18, 0.80, 0.65])
    last = None
    for k in range(6):
        y = 50 + 4 * k * 0.6 + (8 + k) * (1 - np.exp(-X / (15 + 4 * k)))
        ax.plot(X, y, color=BLUE if k == 5 else '#C4C9D0', lw=2.4 if k == 5 else 1.2); last = y
    ax.text(47, last[12] + 1.3, 'six steps per call', color=BLUE, fontsize=10.5, ha='right'); ax.text(98, 55.2, 'one to five', color='#5F6670', fontsize=10, ha='right')
    ax.set_ylim(48, 78); ax.set_yticks([50, 60, 70]); ax.set_xlim(0, 100); ax.grid(ls=(0, (3, 3)), color='#D5D8DC', lw=0.7); ax.set_axisbelow(True)
    ax.spines[['top', 'right']].set_visible(False); ax.tick_params(labelsize=9.5); ax.set_xlabel('updates (thousands)', fontsize=10); ax.set_ylabel('accuracy (%)', fontsize=10)


pair('one-takeaway', focus_bad, focus_good)
