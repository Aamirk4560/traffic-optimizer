"""Analysis of traffic counts taken every 15 minutes."""

import pandas as pd
import plotly.express as px

VEHICLES = {"CarCount": "Cars", "BikeCount": "Bikes", "BusCount": "Buses", "TruckCount": "Trucks"}
REQUIRED = ["Time", "Day of the week", *VEHICLES, "Total", "Traffic Situation"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
SITUATIONS = {"low": "#2a9d8f", "normal": "#8ab17d", "high": "#f4a261", "heavy": "#d1495b"}


def load(file) -> pd.DataFrame:
    data = pd.read_csv(file)
    missing = [column for column in REQUIRED if column not in data.columns]
    if missing:
        raise ValueError(f"The CSV is missing these columns: {', '.join(missing)}")
    if data.empty:
        raise ValueError("The CSV has no rows.")
    try:
        data["Hour"] = pd.to_datetime(data["Time"], format="%I:%M:%S %p").dt.hour
    except ValueError:
        raise ValueError("The Time column must look like 05:45:00 PM.") from None
    return data


def summarize(data: pd.DataFrame) -> str:
    by_hour = data.groupby("Hour")["Total"].mean()
    by_day = data.groupby("Day of the week")["Total"].mean()
    heavy = data["Traffic Situation"].eq("heavy")
    heavy_by_hour = heavy.groupby(data["Hour"]).mean()
    shares = data[list(VEHICLES)].sum() / data["Total"].sum()

    lines = [
        f"Busiest hour: {by_hour.idxmax():02d}:00 ({by_hour.max():.0f} vehicles per reading on average)",
        f"Quietest hour: {by_hour.idxmin():02d}:00 ({by_hour.min():.0f} vehicles per reading)",
        f"Busiest day: {by_day.idxmax()} ({by_day.max():.0f} vehicles per reading)",
        f"Readings with heavy traffic: {heavy.mean():.1%}",
    ]
    if heavy.any():
        lines.append(
            f"Heavy traffic is most common at {heavy_by_hour.idxmax():02d}:00 "
            f"({heavy_by_hour.max():.0%} of readings)"
        )
    lines += [f"{label}: {shares[column]:.1%} of vehicles" for column, label in VEHICLES.items()]
    return "\n".join(lines)


def hourly_chart(data: pd.DataFrame):
    hourly = data.groupby(["Hour", "Traffic Situation"]).size().reset_index(name="Readings")
    return px.bar(
        hourly,
        x="Hour",
        y="Readings",
        color="Traffic Situation",
        category_orders={"Traffic Situation": list(SITUATIONS)},
        color_discrete_map=SITUATIONS,
        title="Traffic situation by hour of the day",
    )


def daily_chart(data: pd.DataFrame):
    daily = data.groupby("Day of the week")["Total"].mean().reset_index()
    return px.bar(
        daily,
        x="Day of the week",
        y="Total",
        category_orders={"Day of the week": DAYS},
        labels={"Total": "Average vehicles per reading"},
        title="Average traffic by day",
    )
