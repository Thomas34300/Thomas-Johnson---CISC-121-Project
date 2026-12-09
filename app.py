
import gradio as gr
import os


def merge_sort(stops, steps):
    if len(stops) <= 1:
        return stops

    # Divide the list into two halves
    middle = len(stops) // 2

    left = merge_sort(stops[:middle], steps)
    right = merge_sort(stops[middle:], steps)

    # Merge the two sorted halves
    merged = []
    i = 0
    j = 0

    # Compare crowd counts and take the larger one first
    while i < len(left) and j < len(right):
        if left[i][1] >= right[j][1]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    # Add remaining elements
    merged.extend(left[i:])
    merged.extend(right[j:])

    steps.append(merged.copy())

    return merged


def rank_shuttle_stops(user_input):

    # Check for empty input
    if not user_input.strip():
        return "Please enter some shuttle stops.", "", ""

    stops = []

    try:
        # Read the input
        for line in user_input.strip().split("\n"):
            parts = line.split(",")

            if len(parts) != 2:
                return "Invalid format. Use: Stop Name, Crowd Count", "", ""

            name = parts[0].strip()
            crowd = int(parts[1].strip())

            if not name:
                return "Stop names cannot be empty.", "", ""

            if crowd < 0:
                return "Crowd counts cannot be negative.", "", ""

            stops.append((name, crowd))

        if len(stops) > 100:
            return "Please enter no more than 100 stops.", "", ""

        if len(stops) == 0:
            return "Please enter at least one stop.", "", ""

        # Run Merge Sort
        steps = []
        result = merge_sort(stops, steps)

        # Create final ranking
        final_result = "\n".join(
            [f"{name}: {crowd} people" for name, crowd in result]
        )

        # Create step display
        step_output = ""

        for i, step in enumerate(steps):
            formatted_step = ", ".join(
                [f"{name} ({crowd})" for name, crowd in step]
            )
            step_output += f"Step {i + 1}: {formatted_step}\n"

        # Recommend the busiest stop
        highest_crowd = result[0][1]

        busiest_stops = [
            name for name, crowd in result
            if crowd == highest_crowd
        ]

        if len(busiest_stops) == 1:
            recommendation = (
                f"Send the extra shuttle to {busiest_stops[0]} "
                f"because it has the highest crowd "
                f"of {highest_crowd} people."
            )
        else:
            recommendation = (
                f"There are multiple stops that are equally busy. The stops: "
                f"{', '.join(busiest_stops)} are the busiest, as "
                f"each have {highest_crowd} people. The extra shuttle is recommended to be sent to one of these stops."
            )

        return final_result, step_output, recommendation

    except ValueError:
        return (
            "Please enter valid whole numbers for crowd counts.",
            "",
            ""
        )


# Gradio interface
with gr.Blocks(title="Shuttle Stop Crowd Ranking") as demo:

    gr.Markdown("# Shuttle Stop Crowd Ranking")

    gr.Markdown(
        "Enter shuttle stops and their crowd counts. "
        "Merge Sort ranks the busiest stops first and "
        "recommends where to send an extra shuttle."
    )

    input_box = gr.Textbox(
        label="Enter Shuttle Stops",
        placeholder="Student Centre, 45\nLibrary, 20\nARC, 60\nResidence, 35",
        lines=6
    )

    sort_button = gr.Button("Rank Shuttle Stops")

    result_box = gr.Textbox(
        label="Final Ranking",
        lines=6
    )

    steps_box = gr.Textbox(
        label="Merge Sort Steps",
        lines=12
    )

    recommendation_box = gr.Textbox(
        label="Extra Shuttle Recommendation",
        lines=3
    )

    sort_button.click(
        fn=rank_shuttle_stops,
        inputs=input_box,
        outputs=[
            result_box,
            steps_box,
            recommendation_box
        ]
    )


if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", 7860))
    )
