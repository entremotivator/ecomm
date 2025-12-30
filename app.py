import streamlit as st

# --------------------
# App Config
# --------------------
st.set_page_config(
    page_title="E-Commerce Product Hub",
    layout="wide"
)

st.title("🛍️ Digital & Service Product Marketplace")
st.markdown("Browse, sell, and manage digital products & services in one place.")

# --------------------
# Product Data
# --------------------
PRODUCTS = {
    "📘 Ebooks": [
        {
            "name": "AI Income Playbook 2026",
            "description": "Learn how to use AI tools to create scalable income streams.",
            "price": "$29",
            "type": "Digital Product"
        },
        {
            "name": "Grant Money Made Simple",
            "description": "Step-by-step system to find, apply, and win grants.",
            "price": "$39",
            "type": "Digital Product"
        },
        {
            "name": "30-Day Digital Business Launch",
            "description": "Daily action plan to launch your online business fast.",
            "price": "$49",
            "type": "Digital Product"
        }
    ],

    "👕 Grandparent Assist T-Shirts": [
        {
            "name": "Promoted to Grandparent – On Call",
            "description": "Fun gift tee for proud grandparents.",
            "price": "$24.99",
            "type": "Physical Product"
        },
        {
            "name": "Grandparent Assist Crew",
            "description": "Clean modern design for everyday wear.",
            "price": "$24.99",
            "type": "Physical Product"
        },
        {
            "name": "Weekend Babysitter. Full-Time Love.",
            "description": "Emotional + humorous bestseller.",
            "price": "$27.99",
            "type": "Physical Product"
        }
    ],

    "🏦 Commercial Lending": [
        {
            "name": "Commercial Loan Pre-Qualification Report",
            "description": "Funding readiness score with lender insights.",
            "price": "$99",
            "type": "Service"
        },
        {
            "name": "Business Funding Blueprint",
            "description": "Understand SBA, private lending, and credit stacking.",
            "price": "$149",
            "type": "Digital Product"
        },
        {
            "name": "Done-For-You Loan Packaging",
            "description": "Full document prep and lender matching.",
            "price": "$1,500+",
            "type": "Service"
        }
    ],

    "🏡 Reverse Mortgage": [
        {
            "name": "Reverse Mortgage Education Kit",
            "description": "Simple explanations, myths vs facts, and FAQs.",
            "price": "$49",
            "type": "Digital Product"
        },
        {
            "name": "Home Equity Strategy Call",
            "description": "Personalized consultation for homeowners.",
            "price": "$197",
            "type": "Service"
        },
        {
            "name": "Reverse Mortgage Readiness Assessment",
            "description": "Online assessment + scored report.",
            "price": "$79",
            "type": "Service"
        }
    ]
}

# --------------------
# Sidebar Navigation
# --------------------
st.sidebar.header("📂 Categories")
category = st.sidebar.radio(
    "Select a category",
    list(PRODUCTS.keys())
)

st.sidebar.markdown("---")
st.sidebar.markdown("🚀 **Built with Streamlit**")
st.sidebar.markdown("Ready for Stripe, WooCommerce & n8n")

# --------------------
# Display Products
# --------------------
st.subheader(category)

cols = st.columns(3)

for idx, product in enumerate(PRODUCTS[category]):
    with cols[idx % 3]:
        st.markdown("### " + product["name"])
        st.caption(product["type"])
        st.write(product["description"])
        st.markdown(f"**Price:** {product['price']}")

        if product["type"] == "Digital Product":
            st.button("📥 Buy & Download", key=product["name"])
        elif product["type"] == "Physical Product":
            st.button("🛒 Add to Cart", key=product["name"])
        else:
            st.button("📞 Book Consultation", key=product["name"])

# --------------------
# Footer
# --------------------
st.markdown("---")
st.markdown(
    "© 2026 | Digital Commerce Platform | Built for AI, Automation & Scale"
)
