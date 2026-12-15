#!/usr/bin/env python3
"""Simple architecture PNG without extra deps (matplotlib from sklearn stack)."""
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

ROOT = Path(__file__).resolve().parents[1]


def box(ax, x, y, w, h, text, fc, ec="black"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02", fc=fc, ec=ec, lw=1.4))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=8, wrap=True)


def arrow(ax, x1, y1, x2, y2, label=""):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="->", lw=1.3, color="#222"))
    if label:
        ax.text((x1 + x2) / 2, (y1 + y2) / 2 + 0.08, label, fontsize=7, ha="center", color="#333")


def main():
    fig, ax = plt.subplots(figsize=(14, 8.5))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 9)
    ax.axis("off")
    ax.set_title("Telco platform-lite — Тема 14 (межі довіри + 4 рівні)", fontsize=13, pad=12)

    ax.add_patch(Rectangle((0.2, 0.3), 13.6, 1.5, fc="#fff3e0", ec="#ef6c00", lw=1.5, ls="--"))
    ax.text(0.35, 1.55, "INTERNET  →  GATEWAY  (межа 1)", fontsize=8, color="#ef6c00")
    box(ax, 0.5, 0.5, 2.2, 1.0, "Клієнт\nCRM / менеджер", "#ffe0b2")

    ax.add_patch(Rectangle((3.1, 2.1), 10.6, 4.4, fc="#e3f2fd", ec="#1565c0", lw=1.5))
    ax.text(3.25, 6.25, "DATA PLANE (високе навантаження)", fontsize=8, color="#1565c0")

    box(ax, 3.4, 3.5, 2.6, 2.2, "ШЛЮЗ (платформа)\nauthn → authz\nrate limit → routing\nCOST + AUDIT sink", "#bbdefb")
    box(ax, 6.5, 5.0, 2.2, 1.1, "ML\nchurn / CLV", "#c8e6c9")
    box(ax, 9.0, 5.0, 2.2, 1.1, "LLM\nexplain + RAG", "#d1c4e9")
    box(ax, 7.6, 2.5, 2.6, 1.4, "АГЕНТ\nguardrail / approval", "#ffcdd2")

    ax.add_patch(Rectangle((0.2, 7.0), 6.2, 1.7, fc="#f3e5f5", ec="#6a1b9a", lw=1.5, ls="--"))
    ax.text(0.35, 8.45, "CONTROL PLANE  →  DATA PLANE  (межа 2)", fontsize=8, color="#6a1b9a")
    box(ax, 0.4, 7.15, 1.8, 1.2, "IdP\nJWT RS256", "#e1bee7")
    box(ax, 2.4, 7.15, 1.8, 1.2, "Git\nRBAC / IDP", "#e1bee7")
    box(ax, 4.4, 7.15, 1.8, 1.2, "CI / IDP\nmanifest", "#e1bee7")

    box(ax, 11.2, 3.0, 2.3, 1.6, "MCP tools\ncatalog / CRM", "#fff9c4")
    ax.text(11.2, 2.55, "агент → tools (межа 3)", fontsize=7, color="#f57f17")

    box(ax, 10.8, 0.45, 2.8, 1.2, "Audit store\nSQLite / ClickHouse", "#b2dfdb")
    box(ax, 7.6, 0.45, 2.8, 1.2, "Cost meter\nна шлюзі (tokens→USD)", "#b2dfdb")

    arrow(ax, 2.7, 1.0, 3.4, 4.0, "JWT")
    arrow(ax, 6.0, 4.6, 7.6, 3.4)
    arrow(ax, 8.9, 3.9, 7.6, 5.0)
    arrow(ax, 8.9, 3.9, 9.0, 5.0)
    arrow(ax, 10.2, 3.2, 11.2, 3.6)
    arrow(ax, 6.0, 3.6, 7.6, 1.05)
    arrow(ax, 6.0, 3.7, 10.8, 1.05)
    arrow(ax, 3.3, 7.15, 4.7, 5.7, "політика")

    out = ROOT / "diagram.png"
    fig.savefig(out, dpi=140, bbox_inches="tight", facecolor="white")
    fig2, ax2 = plt.subplots(figsize=(10, 5.5))
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 6)
    ax2.axis("off")
    ax2.set_title("CLV Predictor — Control Plane vs Data Plane", fontsize=12)
    ax2.add_patch(Rectangle((0.3, 3.3), 9.4, 2.3, fc="#f3e5f5", ec="#6a1b9a", lw=1.5, ls="--"))
    ax2.text(0.45, 5.3, "CONTROL PLANE", color="#6a1b9a", fontsize=9)
    box(ax2, 0.6, 3.5, 2.6, 1.6, "model_card_clv.yaml\nintended_use / GDPR", "#e1bee7")
    box(ax2, 3.6, 3.5, 2.6, 1.6, "Registry alias\nCI-gate", "#e1bee7")
    box(ax2, 6.6, 3.5, 2.6, 1.6, "RBAC + IDP\nmanifest prod min=2", "#e1bee7")
    ax2.add_patch(Rectangle((0.3, 0.3), 9.4, 2.6, fc="#e3f2fd", ec="#1565c0", lw=1.5))
    ax2.text(0.45, 2.55, "DATA PLANE", color="#1565c0", fontsize=9)
    box(ax2, 0.6, 0.55, 2.6, 1.7, "Gateway\ninference /v1/models", "#bbdefb")
    box(ax2, 3.6, 0.55, 2.6, 1.7, "CLV model\nfeature store (no PII)", "#c8e6c9")
    box(ax2, 6.6, 0.55, 2.6, 1.7, "Audit + cost\nhashed customer_ref", "#b2dfdb")
    ax2.annotate("", xy=(5, 2.9), xytext=(5, 3.3),
                 arrowprops=dict(arrowstyle="->", lw=1.5))
    ax2.text(5.15, 3.0, "promote / policy apply", fontsize=8)
    fig2.savefig(ROOT / "docs" / "diagram_control_data_plane.png", dpi=140, bbox_inches="tight", facecolor="white")
    plt.close("all")
    print("wrote", out)


if __name__ == "__main__":
    main()
