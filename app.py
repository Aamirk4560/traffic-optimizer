import gradio as gr

from analysis import daily_chart, hourly_chart, load, summarize
from llm import LLMError, ask

EXAMPLES = ["data/Traffic.csv", "data/TrafficTwoMonth.csv"]


def analyze(file):
    if not file:
        raise gr.Error("Choose a CSV file first.")
    try:
        data = load(file)
    except ValueError as error:
        raise gr.Error(str(error)) from error
    return summarize(data), hourly_chart(data), daily_chart(data)


def suggest(summary):
    if not summary:
        raise gr.Error("Analyze a file first.")
    prompt = (
        f"Traffic counts at one junction, taken every 15 minutes:\n{summary}\n\n"
        "Suggest realistic ways to improve the traffic flow. Refer to the figures above, "
        "and do not invent other statistics."
    )
    try:
        return ask(prompt)
    except LLMError as error:
        raise gr.Error(str(error)) from error


with gr.Blocks(title="Traffic Optimizer") as demo:
    gr.Markdown("# 🚦 Traffic Optimizer\nFind out when a junction is congested and what could help.")
    with gr.Row():
        file_input = gr.File(label="Traffic data (CSV)", file_types=[".csv"], type="filepath")
        summary_output = gr.Textbox(label="Summary", lines=9)
    gr.Examples(EXAMPLES, inputs=file_input)
    with gr.Row():
        analyze_button = gr.Button("Analyze", variant="primary")
        suggest_button = gr.Button("Suggest improvements")
    with gr.Row():
        hourly_output = gr.Plot(label="By hour")
        daily_output = gr.Plot(label="By day")
    suggestions_output = gr.Markdown()

    analyze_button.click(analyze, file_input, [summary_output, hourly_output, daily_output])
    suggest_button.click(suggest, summary_output, suggestions_output)

if __name__ == "__main__":
    demo.launch()
