import streamlit as st
import pandas as pd
from datetime import datetime

# -----------------------------
# App Configuration
# -----------------------------
st.set_page_config(
    page_title="All-In-One Commerce Platform",
    layout="wide"
)

# -----------------------------
# Session State
# -----------------------------
if "cart" not in st.session_state:
    st.session_state.cart = []

if "leads" not in st.session_state:
    st.session_state.leads = []

# -----------------------------
# Header
# -----------------------------
st.title("🛍️ All-In-One Digital & Service Commerce Platform")
st.markdown("""
A unified marketplace for **digital products, physical merchandise, and financial services**.  
Built for automation, scale, and conversion.
""")

# -----------------------------
# Product Catalog
# -----------------------------
PRODUCTS = {
    "📘 Ebooks": {
        "description": "Instant-download digital guides designed to educate, automate, and generate income.",
        "items": [
            {
                "name": "AI Income Playbook 2026",
                "price": 29,
                "type": "Digital Product",
                "details": "Learn AI monetization, automation workflows, and scalable income models."
            },
            {
                "name": "Grant Money Made Simple",
                "price": 39,
                "type": "Digital Product",
                "details": "Templates, strategies, and real examples to win grants."
            },
            {
                "name": "30-Day Digital Business Launch",
                "price": 49,
                "type": "Digital Product",
                "details": "Daily tasks, worksheets, and launch checklists."
            }
        ]
    },

    "👕 Grandparent Assist T-Shirts": {
        "description": "High-emotion, gift-ready apparel designed for grandparents and families.",
        "items": [
            {
                "name": "Promoted to Grandparent – On Call",
                "price": 24.99,
                "type": "Physical Product",
                "details": "Bold typography, premium cotton tee."
            },
            {
                "name": "Grandparent Assist Crew",
                "price": 24.99,
                "type": "Physical Product",
                "details": "Clean modern design. Bestseller."
            },
            {
                "name": "Weekend Babysitter. Full-Time Love.",
                "price": 27.99,
                "type": "Physical Product",
                "details": "Humor + emotion = viral gift product."
            }
        ]
    },

    "🏦 Commercial Lending": {
        "description": "Professional funding services for business owners and investors.",
        "items": [
            {
                "name": "Commercial Loan Pre-Qualification Report",
                "price": 99,
                "type": "Service",
                "details": "Funding readiness score with lender feedback."
            },
            {
                "name": "Business Funding Blueprint",
                "price": 149,
                "type": "Digital Product",
                "details": "Understand SBA, private lenders, and credit stacking."
            },
            {
                "name": "Done-For-You Loan Packaging",
                "price": 1500,
                "type": "Service",
                "details": "Full documentation, underwriting prep, and lender matching."
            }
        ]
    },

    "🏡 Reverse Mortgage": {
        "description": "Educational and consultative solutions for homeowners 62+.",
        "items": [
            {
                "name": "Reverse Mortgage Education Kit",
                "price": 49,
                "type": "Digital Product",
                "details": "Clear explanations, FAQs, and myths vs facts."
            },
            {
                "name": "Home Equity Strategy Call",
                "price": 197,
                "type": "Service",
                "details": "One-on-one personalized consultation."
            },
            {
                "name": "Reverse Mortgage Readiness Assessment",
                "price": 79,
                "type": "Service",
                "details": "Online assessment + scored readiness report."
            }
        ]
    }
}

# -----------------------------
# Sidebar Navigation
# -----------------------------
st.sidebar.title("📂 Navigation")
page = st.sidebar.radio(
    "Go to",
    ["🏠 Home", "🛍️ Marketplace", "🛒 Cart", "📋 Leads & Export"]
)

# -----------------------------
# HOME PAGE
# -----------------------------
if page == "🏠 Home":
    st.subheader("🚀 Platform Overview")

    st.markdown("""
    This platform is designed to:
    - Sell **digital downloads**
    - Manage **physical merchandise**
    - Capture **high-value service leads**
    - Integrate with **Stripe, WooCommerce, n8n, CRM systems**
    """)

    cols = st.columns(4)
    cols[0].metric("Digital Products", "Scalable")
    cols[1].metric("Physical Products", "Brand Driven")
    cols[2].metric("Service Leads", "High Ticket")
    cols[3].metric("Automation Ready", "100%")

# -----------------------------
# MARKETPLACE
# -----------------------------
elif page == "🛍️ Marketplace":
    category = st.selectbox("Select Category", list(PRODUCTS.keys()))

    st.markdown(f"### {category}")
    st.caption(PRODUCTS[category]["description"])

    cols = st.columns(3)

    for i, product in enumerate(PRODUCTS[category]["items"]):
        with cols[i % 3]:
            with st.expander(product["name"], expanded=True):
                st.write(product["details"])
                st.markdown(f"**Price:** ${product['price']}")
                st.caption(product["type"])

                if product["type"] == "Service":
                    with st.form(product["name"]):
                        name = st.text_input("Name")
                        email = st.text_input("Email")
                        submit = st.form_submit_button("📞 Request Consultation")
                        if submit:
                            st.session_state.leads.append({
                                "product": product["name"],
                                "name": name,
                                "email": email,
                                "date": datetime.now()
                            })
                            st.success("Lead submitted!")
                else:
                    if st.button("🛒 Add to Cart", key=product["name"]):
                        st.session_state.cart.append(product)
                        st.success("Added to cart")

# -----------------------------
# CART
# -----------------------------
elif page == "🛒 Cart":
    st.subheader("🛒 Your Cart")

    if not st.session_state.cart:
        st.info("Your cart is empty.")
    else:
        total = 0
        for item in st.session_state.cart:
            st.write(f"• {item['name']} — ${item['price']}")
            total += item["price"]

        st.markdown(f"### Total: ${round(total, 2)}")
        st.button("💳 Proceed to Checkout (Stripe Ready)")

# -----------------------------
# LEADS + EXPORT
# -----------------------------
elif page == "📋 Leads & Export":
    st.subheader("📋 Captured Leads")

    if st.session_state.leads:
        df = pd.DataFrame(st.session_state.leads)
        st.dataframe(df)

        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button(
            "⬇️ Download Leads CSV",
            csv,
            "leads.csv",
            "text/csv"
        )
    else:
        st.info("No leads captured yet.")

# -----------------------------
# FOOTER
# -----------------------------
st.markdown("---")
st.caption("© 2026 | Built for Digital Commerce, Automation & Scale")
