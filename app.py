import logging

import streamlit as st
from graph.workflow import build_workflow

st.set_page_config(
    page_title="AgentDesk | Customer Support",
    page_icon="💬",
    layout="wide"
)

workflow = st.cache_resource(build_workflow)()

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
.stApp { background-color: #F8F5ED; color: #252525; }
[data-testid="stHeader"] { background: #F8F5ED; }
[data-testid="stHeader"] * { color: #252525; }
.block-container { padding-top: 4rem; padding-bottom: 3rem; max-width: 1150px; }
.stApp h3 { color: #252525; }

/* Header */
.brand {
    font-size: 22px; font-weight: 800; color: #252525;
    padding-bottom: 16px; border-bottom: 1px solid #E4E0D7; margin-bottom: 36px;
}
.main-title { font-size: 40px; font-weight: 750; color: #252525; line-height: 1.2; }
.subtitle { color: #66635C; font-size: 16px; margin: 8px 0 28px; }

/* Cards */
.feature-card { padding: 22px; border-radius: 17px; min-height: 140px; margin-bottom: 4px; }
.yellow-card { background: #F6E9A8; }
.pink-card { background: #F3C9DF; }
.green-card { background: #D4E2B5; }
.blue-card { background: #C9D9EF; }
.card-icon { font-size: 24px; margin-bottom: 10px; }
.card-title { font-size: 17px; font-weight: 700; color: #292929; }
.card-description { font-size: 13px; color: #4A4A4A; margin-top: 4px; }

/* Buttons */
.stButton > button {
    border-radius: 10px; border: 1px solid #D9D4C9;
    background: #FFFFFF; color: #252525; font-weight: 600;
}
.stButton > button:hover, .stButton > button:focus-visible {
    border-color: #252525; color: #252525; background: #FFFFFF;
}
.stButton > button[kind="primary"] {
    background: #252525; border-color: #252525; color: #FFFFFF; min-height: 46px;
}
.stButton > button[kind="primary"] p { color: #FFFFFF; }
.stButton > button[kind="primary"]:hover { background: #404040; color: #FFFFFF; }

/* Support section */
.section-title { font-size: 22px; font-weight: 700; color: #252525; margin-top: 30px; }
.section-subtitle { color: #66635C; font-size: 14px; margin: 4px 0 8px; }

/* Message box */
.stTextArea label, .stTextArea label p { color: #252525 !important; font-weight: 600; }
.stTextArea [data-baseweb="textarea"],
.stTextArea [data-baseweb="base-input"] { background: #FFFFFF !important; border-radius: 12px; }
.stTextArea textarea {
    background: #FFFFFF !important; color: #252525 !important;
    -webkit-text-fill-color: #252525 !important; caret-color: #252525;
}
.stTextArea textarea::placeholder {
    color: #77736A !important; -webkit-text-fill-color: #77736A !important; opacity: 1 !important;
}
.stTextArea [data-testid="InputInstructions"] { color: #77736A; }

/* Messages and response */
[data-testid="stAlert"] p, [data-testid="stMarkdownContainer"] li,
[data-testid="stSpinner"] * { color: #252525; }

/* Footer */
.footer { text-align: center; color: #999999; font-size: 12px; margin-top: 50px; }
</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

# Keep HTML unindented and free of blank lines, otherwise
# Markdown shows it on the page as a code block.
st.markdown(
    '<div class="brand">✦ AgentDesk</div>'
    '<div class="main-title">Good day! How can we help?</div>'
    '<div class="subtitle">Get quick answers and assistance with your '
    'orders, payments and more.</div>',
    unsafe_allow_html=True
)


# ---------------- QUICK ACTION CARDS ----------------

if "customer_query" not in st.session_state:
    st.session_state.customer_query = ""


def fill_query(text):
    st.session_state.customer_query = text


cards = [
    ("order", "yellow-card", "📦", "Track order",
     "Get help with your delivery.",
     "I want to check my order status."),
    ("payment", "pink-card", "💳", "Payment help",
     "Having trouble with a payment?",
     "My payment was deducted but my order was not confirmed."),
    ("refund", "green-card", "↩️", "Refunds",
     "Need help with a refund?",
     "I would like to request a refund."),
    ("technical", "blue-card", "🛠️", "Technical help",
     "Something isn't working?",
     "I am experiencing a technical issue."),
]

for column, (key, color, icon, title, description, query) in zip(st.columns(4), cards):
    with column:
        st.markdown(
            f'<div class="feature-card {color}">'
            f'<div class="card-icon">{icon}</div>'
            f'<div class="card-title">{title}</div>'
            f'<div class="card-description">{description}</div>'
            '</div>',
            unsafe_allow_html=True
        )
        st.button(
            "Get help →",
            key=key,
            on_click=fill_query,
            args=(query,),
            use_container_width=True
        )


# ---------------- SUPPORT ASSISTANT ----------------

st.markdown(
    '<div class="section-title">💬 Talk to our AI support assistant</div>'
    '<div class="section-subtitle">Describe your problem and let us help '
    'you find a solution.</div>',
    unsafe_allow_html=True
)

customer_query = st.text_area(
    "Your message",
    key="customer_query",
    height=130,
    placeholder="Tell us what's happening..."
)

if st.button("Send message →", type="primary", use_container_width=True):

    if customer_query.strip():

        try:
            with st.spinner("Your support assistant is working on it..."):
                result = workflow.invoke({"customer_query": customer_query})

            st.success("Your request has been processed!")
            st.markdown("### 💬 Your support response")
            st.write(result["final_response"])

        except Exception:
            logging.exception("Support workflow failed")
            st.error(
                "We're experiencing a temporary issue. "
                "Please try again in a little while."
            )

    else:
        st.warning("Please describe your issue first.")


# ---------------- HOW IT WORKS ----------------

st.markdown("---")

st.markdown("### How AgentDesk works")

step1, step2, step3 = st.columns(3)

with step1:
    st.markdown("**01 · Tell us**")
    st.caption("Describe the issue you're facing.")

with step2:
    st.markdown("**02 · We analyse**")
    st.caption("Our AI understands your request.")

with step3:
    st.markdown("**03 · Get assistance**")
    st.caption("Receive a solution or support ticket.")


# ---------------- FOOTER ----------------

st.markdown(
    '<div class="footer">✦ AgentDesk AI · Making customer support simpler.</div>',
    unsafe_allow_html=True
)