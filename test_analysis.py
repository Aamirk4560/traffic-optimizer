import io

import pytest

import app
from analysis import load, summarize


@pytest.mark.parametrize("file", app.EXAMPLES)
def test_sample_files(file):
    summary, hourly, daily = app.analyze(file)
    assert "Busiest hour" in summary
    assert hourly.data and daily.data


def test_summary_values():
    data = load(
        io.StringIO(
            "Time,Day of the week,CarCount,BikeCount,BusCount,TruckCount,Total,Traffic Situation\n"
            "05:00:00 PM,Monday,60,20,10,10,100,heavy\n"
            "05:15:00 PM,Monday,60,20,10,10,100,normal\n"
            "03:00:00 AM,Sunday,0,0,0,10,10,low\n"
        )
    )
    summary = summarize(data)
    assert "Busiest hour: 17:00 (100 vehicles" in summary
    assert "Heavy traffic is most common at 17:00 (50% of readings)" in summary
    assert "Cars: 57.1% of vehicles" in summary


def test_missing_columns():
    with pytest.raises(ValueError, match="BusCount"):
        load(io.StringIO("Time,Total\n1,2\n"))
