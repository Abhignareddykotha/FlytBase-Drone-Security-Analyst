import streamlit as st
import pandas as pd
import os

# Page settings
st.set_page_config(
    page_title="Drone Security Analyst",
    page_icon="🚁",
    layout="wide"
)

# File paths
report_path = "logs/drone_security_report.csv"
summary_path = "logs/context_summary.txt"
caption_path = "data/frame_captions.csv"
telemetry_path = "data/telemetry.csv"


# Main title
st.title("🚁 Drone Security Analyst")
st.write("Drone monitoring and security analysis dashboard.")


# Load security report
if os.path.exists(report_path):

    report = pd.read_csv(report_path)
    report = report.fillna("Unknown")

    # Convert important columns to text
    for column in ["object", "location", "priority", "alert", "frame", "time"]:
        if column in report.columns:
            report[column] = report[column].astype(str)

    # Calculate detection counts
    total = len(report)

    people = len(
        report[report["object"].str.lower() == "person"]
    )

    vehicle_types = ["car", "bus", "truck", "motorcycle"]

    vehicles = len(
        report[report["object"].str.lower().isin(vehicle_types)]
    )

    high = len(
        report[report["priority"].str.lower() == "high"]
    )

    medium = len(
        report[report["priority"].str.lower() == "medium"]
    )

    low = len(
        report[report["priority"].str.lower() == "low"]
    )

    # Security overview
    st.header("Security Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Detections", total)
    col2.metric("People Detected", people)
    col3.metric("Vehicles Detected", vehicles)

    st.divider()

    # Security alert summary
    st.subheader("🚨 Security Alert Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric("🔴 High Priority", high)
    col2.metric("🟠 Medium Priority", medium)
    col3.metric("🟢 Low Priority", low)

    st.divider()

    # Security alerts
    st.subheader("🚨 Security Alerts")

    alerts = report[
        report["priority"].str.lower().isin(["high", "medium"])
    ]

    if not alerts.empty:
        st.dataframe(alerts, width="stretch")
    else:
        st.success("No high or medium priority alerts.")

    st.divider()

    # Search security events
    st.subheader("🔍 Search Security Events")

    search_text = st.text_input(
        "Search by object, location, time or alert",
        placeholder="Example: Show all vehicles near the main gate"
    )

    if search_text:

        search_query = search_text.lower()
        filtered = report.copy()

        # Search by object
        if any(word in search_query for word in
               ["person", "people", "human"]):

            filtered = filtered[
                filtered["object"].str.lower() == "person"
            ]

        elif any(word in search_query for word in
                 ["vehicle", "vehicles", "car", "bus", "truck", "motorcycle"]):

            filtered = filtered[
                filtered["object"].str.lower().isin(vehicle_types)
            ]

        # Search by location
        if "gate" in search_query:
            filtered = filtered[
                filtered["location"].str.contains(
                    "Main Gate", case=False, na=False
                )
            ]

        elif "garage" in search_query:
            filtered = filtered[
                filtered["location"].str.contains(
                    "Garage", case=False, na=False
                )
            ]

        elif "parking" in search_query:
            filtered = filtered[
                filtered["location"].str.contains(
                    "Parking", case=False, na=False
                )
            ]

        # Search by priority
        if "high" in search_query:
            filtered = filtered[
                filtered["priority"].str.lower() == "high"
            ]

        elif "medium" in search_query:
            filtered = filtered[
                filtered["priority"].str.lower() == "medium"
            ]

        elif "low" in search_query:
            filtered = filtered[
                filtered["priority"].str.lower() == "low"
            ]

        # Search by time
        if ":" in search_query:
            filtered = filtered[
                filtered["time"].str.contains(
                    search_query, case=False, na=False
                )
            ]

        if not filtered.empty:
            st.dataframe(filtered, width="stretch")
        else:
            st.info("No matching security events found.")

        st.write("Matching records:", len(filtered))

    else:
        st.info("Enter a keyword or question to search security events.")

    st.divider()

    # All detection records
    st.subheader("📋 All Detection Records")

    object_options = ["All"] + sorted(
        report["object"].unique().tolist()
    )

    selected_object = st.selectbox(
        "Filter by object",
        object_options
    )

    if selected_object != "All":
        filtered_report = report[
            report["object"] == selected_object
        ]
    else:
        filtered_report = report

    st.dataframe(filtered_report, width="stretch")

    st.divider()

    # Object detection chart
    st.subheader("📊 Object Detection Summary")

    st.bar_chart(report["object"].value_counts())

    # Location chart
    st.subheader("📍 Location-wise Detection Summary")

    st.bar_chart(report["location"].value_counts())

    st.divider()

    # Security recommendations
    st.subheader("🛡️ Security Recommendations")

    if high > 0:
        st.warning(
            "Some person detections have high confidence. "
            "Review the corresponding frames."
        )

    if people > 0:
        st.info(
            "People were detected in the monitored area. "
            "Check their locations and frame details."
        )

    if vehicles > 0:
        st.info(
            "Vehicles were detected. Review their activity "
            "and check whether they are expected."
        )

    if high == 0 and medium == 0:
        st.success(
            "No high or medium priority detections to review."
        )

else:
    st.warning(
        "Security report not found. Run drone_agent.py first."
    )


st.divider()

# Context summary
st.header("🧠 Drone Activity Context")

if os.path.exists(summary_path):

    with open(summary_path, "r", encoding="utf-8") as file:
        summary = file.read()

    st.text(summary)

else:
    st.info(
        "Run context_summary.py to generate the activity summary."
    )


st.divider()

# Frame descriptions
st.header("🎥 AI Frame Descriptions")

if os.path.exists(caption_path):

    captions = pd.read_csv(caption_path)

    st.dataframe(captions, width="stretch")

else:
    st.info(
        "Run frame_captions.py to generate frame descriptions."
    )


st.divider()

# Drone telemetry
st.header("🚁 Drone Telemetry")

if os.path.exists(telemetry_path):

    telemetry = pd.read_csv(telemetry_path)

    st.dataframe(telemetry, width="stretch")

else:
    st.info("Drone telemetry data is not available.")


st.divider()

# Ask the Drone Security Agent
st.header("🤖 Ask the Drone Security Agent")

st.write(
    "Ask questions about detected objects, locations, "
    "security alerts and drone activity."
)

question = st.text_input(
    "Enter your question:",
    placeholder="Example: How many people were detected?"
)

if st.button("Ask Agent"):

    if not question.strip():
        st.warning("Please enter a question.")

    elif os.path.exists(report_path):

        data = pd.read_csv(report_path)
        data = data.fillna("Unknown")

        data["object"] = data["object"].astype(str).str.lower()
        data["location"] = data["location"].astype(str)
        data["priority"] = data["priority"].astype(str).str.lower()

        question_text = question.lower()

        results = data.copy()

        # Filter by object
        if any(word in question_text for word in
               ["person", "people", "human"]):

            results = results[
                results["object"] == "person"
            ]

        elif any(word in question_text for word in
                 ["vehicle", "vehicles", "car", "bus", "truck", "motorcycle"]):

            results = results[
                results["object"].isin(vehicle_types)
            ]

        # Filter by location
        if "gate" in question_text:
            results = results[
                results["location"].str.contains(
                    "Main Gate", case=False, na=False
                )
            ]

        elif "garage" in question_text:
            results = results[
                results["location"].str.contains(
                    "Garage", case=False, na=False
                )
            ]

        elif "parking" in question_text:
            results = results[
                results["location"].str.contains(
                    "Parking", case=False, na=False
                )
            ]

        # Filter by priority
        if "high" in question_text:
            results = results[
                results["priority"] == "high"
            ]

        elif "medium" in question_text:
            results = results[
                results["priority"] == "medium"
            ]

        elif "low" in question_text:
            results = results[
                results["priority"] == "low"
            ]

        # Answer questions about counts
        if any(word in question_text for word in
               ["how many", "count", "number of", "total"]):

            if any(word in question_text for word in
                   ["person", "people", "human"]):

                st.success(
                    f"The system detected {len(results)} people."
                )

            elif any(word in question_text for word in
                     ["vehicle", "vehicles", "car", "bus", "truck"]):

                st.success(
                    f"The system detected {len(results)} vehicles."
                )

            elif "high" in question_text:
                st.success(
                    f"There are {len(results)} high priority records."
                )

            else:
                st.success(
                    f"Total matching records: {len(results)}"
                )

        # Show matching records
        elif any(word in question_text for word in
                 ["show", "find", "list", "where", "which"]):

            if not results.empty:
                st.write("### Matching Security Events")
                st.dataframe(results, width="stretch")
                st.write("Matching records:", len(results))
            else:
                st.info("No matching events found.")

        # Show frame descriptions
        elif any(word in question_text for word in
                 ["describe", "description", "frames", "caption"]):

            if os.path.exists(caption_path):

                captions = pd.read_csv(caption_path)

                st.write("### Frame Descriptions")
                st.dataframe(captions, width="stretch")

            else:
                st.warning("Frame descriptions are not available.")

        # Overall activity summary
        elif any(word in question_text for word in
                 ["summary", "activity", "overview"]):

            st.write("### Drone Activity Summary")

            st.write("Total detections:", len(data))

            st.write(
                "People detected:",
                len(data[data["object"] == "person"])
            )

            st.write(
                "Vehicles detected:",
                len(data[data["object"].isin(vehicle_types)])
            )

            st.write("Locations monitored:")

            st.write(
                data["location"].value_counts().to_dict()
            )

        else:
            st.info(
                "Try asking about people, vehicles, locations, "
                "priority alerts, frame descriptions or activity summary."
            )

    else:
        st.warning("Run drone_agent.py first.")


st.divider()

# Footer
st.caption(
    "Drone Security Analyst | FlytBase AI Engineer Assignment"
)