import streamlit as st
import csv
import io

from agent_logic import generate_content_plan

st.set_page_config(page_title="AI Social Media Content Agent", layout="wide")

st.title("AI Social Media Content Agent")

st.write(
    "Generate a multi-day social media content plan based on your brand, niche, "
    "audience, goal, and tone. This version runs 100% locally with a rule-based engine."
)

# --- Form ---
with st.form("input_form"):
    brand = st.text_input("Brand / Business Name")
    niche = st.text_input("Niche (e.g., fitness, edtech, cafe)")
    audience = st.text_area("Target Audience (e.g., college students, working professionals)")
    platforms = st.multiselect(
        "Platforms",
        ["Instagram", "LinkedIn", "Twitter (X)", "Facebook"]
    )
    goal = st.selectbox("Content Goal", ["Awareness", "Engagement", "Lead Generation"])
    tone = st.selectbox("Tone of Voice", ["Professional", "Fun", "Emotional", "Bold"])
    days = st.slider("Number of days for content plan", 3, 14, 7)

    submitted = st.form_submit_button("Generate Plan")

if submitted:
    if not brand or not niche or not audience:
        st.error("Please fill in Brand, Niche, and Audience.")
    else:
        with st.spinner("Generating content plan (no external API, fully local)..."):
            plan = generate_content_plan(
                brand=brand,
                niche=niche,
                audience=audience,
                platforms=platforms,
                goal=goal,
                tone=tone,
                days=days,
            )

        if not plan:
            st.error("No plan generated. Please try again.")
        else:
            st.success("Plan generated successfully!")

            # Show as table (no pandas, no pyarrow)
            st.subheader("Content Plan Preview")
            st.write(f"Total posts: {len(plan)}")

            # Simple HTML table rendering
            headers = ["day", "platform", "post_idea", "caption", "hashtags", "suggested_time"]

            table_html = "<table border='1' style='border-collapse: collapse; width: 100%; font-size: 14px;'>"
            table_html += "<tr>" + "".join(f"<th>{h}</th>" for h in headers) + "</tr>"

            for row in plan:
                table_html += "<tr>" + "".join(
                    f"<td style='vertical-align: top; padding: 4px;'>{row.get(h, '')}</td>"
                    for h in headers
                ) + "</tr>"

            table_html += "</table>"

            st.markdown(table_html, unsafe_allow_html=True)

            # --- CSV Download ---
            output = io.StringIO()
            writer = csv.DictWriter(output, fieldnames=headers)
            writer.writeheader()
            writer.writerows(plan)
            csv_data = output.getvalue()

            st.download_button(
                label="Download Plan as CSV",
                data=csv_data,
                file_name=f"{brand.replace(' ', '_').lower()}_content_plan.csv",
                mime="text/csv",
            )
