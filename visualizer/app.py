#!/usr/bin/env python3


import os
import sys

try:
    import matplotlib.pyplot as plt
    import pandas as pd
    import numpy as np
except ImportError:
    print("\n  Missing packages! Run: pip install matplotlib pandas numpy\n")
    sys.exit(1)

SEP  = "=" * 56
LINE = "-" * 56

SAMPLE_DATA = {
    "monthly_sales": {
        "Month":  ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"],
        "Sales":  [4200, 3800, 5100, 4700, 6200, 5800, 7100, 6900, 5400, 6100, 7800, 8900],
        "Target": [4000, 4000, 5000, 5000, 6000, 6000, 7000, 7000, 6000, 6000, 7500, 8000],
    },
    "programming_languages": {
        "Language":  ["Python","JavaScript","Java","C++","TypeScript","Go","Rust","PHP"],
        "Popularity": [30.2, 24.5, 17.8, 10.1, 8.9, 4.2, 2.1, 2.2],
    },
    "student_scores": {
        "Student": ["Alice","Bob","Charlie","Diana","Eve","Frank","Grace","Heidi"],
        "Math":    [88, 72, 95, 61, 84, 77, 91, 69],
        "Science": [82, 68, 91, 75, 79, 83, 87, 74],
        "English": [91, 85, 78, 88, 92, 71, 84, 88],
    }
}

# ── CHART FUNCTIONS ───────────────────────────────────────────────────────────
def set_style():
    plt.style.use("dark_background")
    plt.rcParams.update({
        "axes.facecolor":  "#161b22",
        "figure.facecolor":"#0d1117",
        "axes.edgecolor":  "#30363d",
        "grid.color":      "#21262d",
        "text.color":      "#e6edf3",
        "axes.labelcolor": "#8b949e",
        "xtick.color":     "#8b949e",
        "ytick.color":     "#8b949e",
    })

def bar_chart(df, x_col, y_col, title="Bar Chart"):
    set_style()
    fig, ax = plt.subplots(figsize=(10, 5))
    colors  = plt.cm.viridis([i/len(df) for i in range(len(df))])
    bars    = ax.bar(df[x_col], df[y_col], color=colors, edgecolor="#30363d")
    for bar in bars:
        ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.5,
                str(round(bar.get_height(),1)), ha='center', va='bottom',
                fontsize=8, color="#8b949e")
    ax.set_title(title, fontsize=14, pad=15)
    ax.set_xlabel(x_col); ax.set_ylabel(y_col)
    ax.grid(axis='y', alpha=0.3)
    plt.tight_layout(); plt.show()

def line_chart(df, x_col, y_cols, title="Line Chart"):
    set_style()
    fig, ax = plt.subplots(figsize=(10, 5))
    colors  = ["#58a6ff","#3fb950","#e3b341","#f85149","#d2a8ff"]
    for i, col in enumerate(y_cols):
        ax.plot(df[x_col], df[col], marker='o', label=col,
                color=colors[i % len(colors)], linewidth=2, markersize=5)
    ax.set_title(title, fontsize=14, pad=15)
    ax.set_xlabel(x_col); ax.legend()
    ax.grid(alpha=0.3)
    plt.tight_layout(); plt.show()

def pie_chart(df, label_col, value_col, title="Pie Chart"):
    set_style()
    fig, ax  = plt.subplots(figsize=(8, 6))
    colors   = plt.cm.Set3(range(len(df)))
    wedges, texts, autotexts = ax.pie(
        df[value_col], labels=df[label_col], autopct="%1.1f%%",
        colors=colors, startangle=140, pctdistance=0.85
    )
    for text in autotexts: text.set_color("#0d1117")
    ax.set_title(title, fontsize=14, pad=15)
    plt.tight_layout(); plt.show()

def scatter_chart(df, x_col, y_col, title="Scatter Chart"):
    set_style()
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.scatter(df[x_col], df[y_col], color="#58a6ff", alpha=0.7,
               edgecolors="#30363d", s=80)
    m, b = np.polyfit(df[x_col], df[y_col], 1)
    x_line = np.linspace(df[x_col].min(), df[x_col].max(), 100)
    ax.plot(x_line, m*x_line+b, color="#f85149", linestyle="--", linewidth=1.5, label="Trend")
    ax.set_title(title, fontsize=14, pad=15)
    ax.set_xlabel(x_col); ax.set_ylabel(y_col)
    ax.legend(); ax.grid(alpha=0.3)
    plt.tight_layout(); plt.show()

def grouped_bar(df, x_col, y_cols, title="Grouped Bar Chart"):
    set_style()
    x      = np.arange(len(df[x_col]))
    width  = 0.25
    colors = ["#58a6ff","#3fb950","#e3b341"]
    fig, ax = plt.subplots(figsize=(11, 5))
    for i, col in enumerate(y_cols):
        ax.bar(x + i*width, df[col], width, label=col, color=colors[i % len(colors)])
    ax.set_xticks(x + width); ax.set_xticklabels(df[x_col])
    ax.set_title(title, fontsize=14, pad=15)
    ax.legend(); ax.grid(axis='y', alpha=0.3)
    plt.tight_layout(); plt.show()

# ── MAIN MENU ─────────────────────────────────────────────────────────────────
def print_banner():
    print()
    print(SEP)
    print("       📊  DATA VISUALIZER  📊")
    print("   Bar · Line · Pie · Scatter · CSV Support")
    print(SEP)
    print()

def print_menu():
    print("  SAMPLE DATA CHARTS:")
    print("  1. Bar chart    — Monthly sales")
    print("  2. Line chart   — Sales vs Target")
    print("  3. Pie chart    — Programming languages")
    print("  4. Grouped bar  — Student scores")
    print("  5. Scatter plot — Math vs Science scores")
    print()
    print("  CSV CHARTS:")
    print("  6. Bar chart from CSV file")
    print("  7. Line chart from CSV file")
    print()
    print("  q. Quit")
    print()

def load_csv():
    path = input("  CSV file path: ").strip().strip('"')
    if not os.path.exists(path):
        print(f"\n  File not found: {path}\n"); return None
    try:
        df = pd.read_csv(path)
        print(f"\n  Loaded! Columns: {list(df.columns)}")
        return df
    except Exception as e:
        print(f"\n  Error: {e}\n"); return None

def pick_column(df, prompt):
    cols = list(df.columns)
    for i, c in enumerate(cols, 1): print(f"    {i}. {c}")
    try:
        n = int(input(f"  {prompt} (number): ")) - 1
        return cols[n]
    except: return cols[0]

def main():
    print_banner()
    print_menu()

    while True:
        try:
            choice = input("visualizer> ").strip().lower()
        except (KeyboardInterrupt, EOFError):
            print("\n  Goodbye! 📊\n"); break

        if choice == "q":
            print("\n  Goodbye! 📊\n"); break

        elif choice == "1":
            df = pd.DataFrame(SAMPLE_DATA["monthly_sales"])
            bar_chart(df, "Month", "Sales", "Monthly Sales 2026")

        elif choice == "2":
            df = pd.DataFrame(SAMPLE_DATA["monthly_sales"])
            line_chart(df, "Month", ["Sales","Target"], "Sales vs Target 2026")

        elif choice == "3":
            df = pd.DataFrame(SAMPLE_DATA["programming_languages"])
            pie_chart(df, "Language", "Popularity", "Programming Language Popularity")

        elif choice == "4":
            df = pd.DataFrame(SAMPLE_DATA["student_scores"])
            grouped_bar(df, "Student", ["Math","Science","English"], "Student Scores by Subject")

        elif choice == "5":
            df = pd.DataFrame(SAMPLE_DATA["student_scores"])
            scatter_chart(df, "Math", "Science", "Math vs Science Scores")

        elif choice == "6":
            df = load_csv()
            if df is not None:
                print("\n  Pick X column:"); x = pick_column(df, "X axis")
                print("\n  Pick Y column:"); y = pick_column(df, "Y axis")
                bar_chart(df, x, y, f"{y} by {x}")

        elif choice == "7":
            df = load_csv()
            if df is not None:
                print("\n  Pick X column:"); x = pick_column(df, "X axis")
                num_cols = [c for c in df.columns if c != x and pd.api.types.is_numeric_dtype(df[c])]
                line_chart(df, x, num_cols, "Line Chart from CSV")

        elif choice == "menu": print_menu()
        else: print(f"\n  Invalid choice. Type 1-7 or q.\n")

if __name__ == "__main__":
    main()