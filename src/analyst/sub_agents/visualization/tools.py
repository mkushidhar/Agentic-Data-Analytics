from pathlib import Path
import matplotlib.pyplot as plt


CHART_DIR = Path("charts")
CHART_DIR.mkdir(exist_ok=True)


def generate_chart(
    data: list[dict],
    chart_type: str,
    x_column: str,
    y_columns: list[str],   # <- changed
    chart_name: str,
    colors: dict | None = None,
) -> dict:

    plt.figure(figsize=(10, 5))

    x_values = [
        row[x_column]
        for row in data
    ]

    if chart_type == "line":

        for y_column in y_columns:

            y_values = [
                row[y_column]
                for row in data
            ]

            color = None

            if colors:
                color = colors.get(y_column)

            plt.plot(
                x_values,
                y_values,
                label=y_column,
                color=color,
            )

        plt.legend()


    elif chart_type == "bar":

        y_column = y_columns[0]

        y_values = [
            row[y_column]
            for row in data
        ]

        plt.bar(
            x_values,
            y_values,
        )

    else:

        return {
            "status": "error",
            "message": f"Unsupported chart type: {chart_type}",
        }

    plt.xlabel(x_column)

    chart_path = (
        CHART_DIR / f"{chart_name}.png"
    )

    plt.savefig(chart_path)

    plt.close()

    return {
        "status": "success",
        "chart_path": str(chart_path),
    }