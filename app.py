import streamlit as st

st.set_page_config(
    page_title="STP Process Flow Diagram",
    layout="wide"
)

st.title("Sewage Treatment Plant")
st.subheader("Process Flow Diagram")

# Define our Graphviz diagram
diagram = """
digraph STP {

    rankdir=LR;
    bgcolor="transparent";

    node [
        shape=box,
        style="rounded,filled",
        fillcolor="#DBEAFE",
        color="#2563EB",
        fontname="Arial",
        fontsize=12,
        margin=0.2
    ];

    edge [
        color="#475569",
        arrowsize=0.8
    ];

    Screening [label="Inlet Screening\\n& Grit Removal"];
    Primary [label="Primary\\nSedimentation"];
    Biological [label="Biological\\nTreatment"];
    Clarifiers [label="Secondary\\nClarifiers"];
    Disinfection [label="Disinfection"];
    Effluent [label="Treated\\nEffluent"];

    Sludge [
        label="Sludge\\nTreatment",
        fillcolor="#FEF3C7",
        color="#D97706"
    ];

    Screening -> Primary;
    Primary -> Biological;
    Biological -> Clarifiers;
    Clarifiers -> Disinfection;
    Disinfection -> Effluent;

    Primary -> Sludge;
    Clarifiers -> Sludge;
}
"""

# Display the diagram
st.graphviz_chart(diagram, width="stretch")

st.divider()

st.caption("STP Process Flow Diagram | Graphviz + Streamlit")
