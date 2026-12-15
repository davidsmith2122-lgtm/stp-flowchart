import streamlit as st

st.set_page_config(
    page_title="STP Process Flow Diagram",
    layout="wide"
)

st.title("Sewage Treatment Plant")
st.subheader("Process Flow Diagram")

diagram = r"""
digraph STP {

    graph [
        rankdir=LR,
        bgcolor="transparent",
        nodesep=0.7,
        ranksep=0.9,
        splines=ortho,
        pad=0.3
    ];

    node [
        shape=box,
        style="rounded,filled",
        fillcolor="#DBEAFE",
        color="#2563EB",
        fontcolor="#111827",
        fontname="Arial",
        fontsize=12,
        fixedsize=true,
        width=2.0,
        height=0.85,
        penwidth=1.5
    ];

    edge [
        color="#475569",
        penwidth=1.5,
        arrowsize=0.8
    ];

    // Main treatment train
    Screening [label="Inlet Screening\n& Grit Removal"];
    Primary [label="Primary\nSedimentation"];
    Biological [label="Biological\nTreatment"];
    Clarifiers [label="Secondary\nClarifiers"];
    Disinfection [label="Disinfection"];
    Effluent [label="Treated\nEffluent"];

    // Sludge treatment
    Sludge [
        label="Sludge\nTreatment",
        fillcolor="#FEF3C7",
        color="#D97706"
    ];

    // Main flow path
    Screening:e -> Primary:w [weight=100];
    Primary:e -> Biological:w [weight=100];
    Biological:e -> Clarifiers:w [weight=100];
    Clarifiers:e -> Disinfection:w [weight=100];
    Disinfection:e -> Effluent:w [weight=100];

    // Sludge connections should not distort main layout
    Primary:s -> Sludge:w [
        constraint=false,
        color="#B45309"
    ];

    Clarifiers:s -> Sludge:n [
        constraint=false,
        color="#B45309"
    ];

    // Keep sludge treatment beneath the main process
    { rank=same; Clarifiers; Sludge; }

    Clarifiers -> Sludge [
        style=invis,
        weight=10
    ];
}
"""

st.graphviz_chart(diagram, width="stretch")

st.divider()
st.caption("STP Process Flow Diagram | Graphviz + Streamlit")
