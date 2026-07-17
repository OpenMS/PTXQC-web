from src.common.common import page_setup
from src.Workflow import Workflow

page_setup()

wf = Workflow()

wf.show_parameter_section()

# Configuration is optional — always offer the link to step 3.
import streamlit as st
st.divider()
st.page_link(
    "content/ptxqc_run.py", label="Next step: **3. Create Report**", icon="➡️"
)
