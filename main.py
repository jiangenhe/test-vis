import pandas as pd
import plotly.express as px


def main():
    # Load the tornado dataset
    df = pd.read_csv("Tornados-US-2011-2022.csv")

    # Count the number of tornadoes per year
    tornado_counts = df.groupby("yr").size().reset_index(name="count")

    # Create a bar chart
    fig = px.bar(
        tornado_counts,
        x="yr",
        y="count",
        title="Number of Tornadoes per Year (2011–2022)",
        labels={"yr": "Year", "count": "Number of Tornadoes"},
    )

    fig.update_layout(xaxis=dict(dtick=1))
    fig.show()


if __name__ == "__main__":
    main()
