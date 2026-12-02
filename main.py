import streamlit as st
import json
import random
import string
import os
from datetime import datetime

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="NeoBank | Digital Banking",
    page_icon="💳",
    layout="centered",
    initial_sidebar_state="expanded",
)

# --- CUSTOM CSS FOR MODERN UI/UX ---
st.markdown(
    """
    <style>
    /* Main Background */
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 50%, #0f172a 100%);
        color: #f8fafc;
    }

    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background: rgba(15, 23, 42, 0.92);
        border-right: 1px solid rgba(148, 163, 184, 0.15);
    }

    /* Hero Banner */
    .hero-box {
        background: linear-gradient(90deg, #6366f1 0%, #8b5cf6 50%, #ec4899 100%);
        padding: 1.6rem 2rem;
        border-radius: 18px;
        margin-bottom: 1.5rem;
        box-shadow: 0 10px 30px rgba(99, 102, 241, 0.35);
    }
    .hero-title {
        font-size: 2rem;
        font-weight: 800;
        color: #ffffff;
        margin: 0;
        letter-spacing: -0.5px;
    }
    .hero-subtitle {
        font-size: 0.95rem;
        color: #e0e7ff;
        margin-top: 0.3rem;
    }

    /* Glassmorphism Form Container */
    div[data-testid="stForm"] {
        background: rgba(30, 41, 59, 0.65);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(148, 163, 184, 0.2);
        border-radius: 16px;
        padding: 1.5rem;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.25);
    }

    /* Primary Buttons */
    div.stButton > button, div[data-testid="stFormSubmitButton"] > button {
        width: 100%;
        background: linear-gradient(90deg, #10b981 0%, #059669 100%);
        color: white;
        font-weight: 700;
        border: none;
        border-radius: 10px;
        padding: 0.65rem 1.2rem;
        transition: all 0.25s ease;
        box-shadow: 0 4px 14px rgba(16, 185, 129, 0.35);
    }
    div.stButton > button:hover, div[data-testid="stFormSubmitButton"] > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(16, 185, 129, 0.55);
        color: #ffffff;
    }

    /* Virtual Bank Card UI */
    .bank-card {
        background: linear-gradient(135deg, #1e293b 0%, #312e81 55%, #4f46e5 100%);
        border: 1px solid rgba(255, 255, 255, 0.2);
        border-radius: 20px;
        padding: 1.6rem;
        color: white;
        box-shadow: 0 15px 35px rgba(0, 0, 0, 0.4);
        margin: 1rem 0 1.5rem 0;
        position: relative;
        overflow: hidden;
    }
    .card-chip {
        width: 42px;
        height: 30px;
        background: linear-gradient(135deg, #fbbf24, #d97706);
        border-radius: 6px;
        margin-bottom: 1rem;
    }
    .card-number {
        font-family: 'Courier New', monospace;
        font-size: 1.5rem;
        letter-spacing: 3px;
        font-weight: 700;
        color: #f8fafc;
        margin: 0.6rem 0;
    }
    .card-label {
        font-size: 0.7rem;
        text-transform: uppercase;
        letter-spacing: 1.2px;
        color: #cbd5e1;
    }
    .card-value {
        font-size: 1rem;
        font-weight: 600;
        color: #ffffff;
    }

    /* Metric Box */
    .metric-tile {
        background: rgba(30, 41, 59, 0.8);
        border-left: 4px solid #38bdf8;
        padding: 1rem 1.2rem;
        border-radius: 12px;
        margin-bottom: 1rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# --- BANK BACKEND LOGIC ---
class Bank:
    database = "data.json"

    @classmethod
    def load_data(cls):
        if not os.path.exists(cls.database):
            with open(cls.database, "w") as fs:
                json.dump([], fs)
            return []
        try:
            with open(cls.database, "r") as fs:
                return json.load(fs)
        except json.JSONDecodeError:
            return []

    @classmethod
    def save_data(cls, data):
        with open(cls.database, "w") as fs:
            json.dump(data, fs, indent=4)

    @classmethod
    def generate_account(cls):
        digit = random.choices(string.digits, k=3)
        alpha = random.choices(string.ascii_letters, k=2)
        special = random.choices("!@#$%^&*", k=1)
        all_chars = digit + alpha + special
        random.shuffle(all_chars)
        return "".join(all_chars)

    @classmethod
    def find_user(cls, account_no, pin):
        data = cls.load_data()
        for user in data:
            if user["accountNo"] == account_no and user["pin"] == pin:
                return user, data
        return None, data


def render_virtual_card(user):
    st.markdown(
        f"""
        <div class="bank-card">
            <div style="display:flex; justify-content:space-between; align-items:center;">
                <div class="card-chip"></div>
                <span style="font-weight:800; font-size:1.1rem; letter-spacing:1px; color:#a5b4fc;">NEOBANK PLATINUM</span>
            </div>
            <div class="card-label">Account ID</div>
            <div class="card-number">{user['accountNo']}</div>
            <div style="display:flex; justify-content:space-between; margin-top:1.2rem;">
                <div>
                    <div class="card-label">Account Holder</div>
                    <div class="card-value">{user['name'].upper()}</div>
                </div>
                <div style="text-align:right;">
                    <div class="card-label">Available Balance</div>
                    <div class="card-value" style="color:#34d399; font-size:1.2rem;">₹ {user['balance']:,.2f}</div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# --- HERO HEADER ---
st.markdown(
    """
    <div class="hero-box">
        <div class="hero-title">💳 NeoBank Digital Portal</div>
        <div class="hero-subtitle">Fast, secure & colorful personal banking at your fingertips.</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# --- SIDEBAR NAVIGATION ---
st.sidebar.markdown("## 🧭 Banking Services")
menu = st.sidebar.radio(
    "Choose an action:",
    [
        "✨ Create Account",
        "💰 Deposit Money",
        "💸 Withdraw Money",
        "🪪 Account Details",
        "⚙️ Update Profile",
        "🗑️ Delete Account",
    ],
)

st.sidebar.markdown("---")
all_accounts = Bank.load_data()
st.sidebar.metric(label="Total Active Accounts", value=len(all_accounts))
st.sidebar.caption("🔒 Secured with 4-Digit PIN Verification")


# --- 1. CREATE ACCOUNT ---
if menu == "✨ Create Account":
    st.markdown("### ✨ Open a New NeoBank Account")
    st.caption("Applicants must be 18+ years old with a 4-digit security PIN.")

    with st.form("create_form"):
        col1, col2 = st.columns(2)
        with col1:
            name = st.text_input("👤 Full Name", placeholder="e.g. Aarav Sharma")
            phone = st.text_input("📱 Contact Number", placeholder="e.g. 9876543210")
        with col2:
            age = st.number_input("🎂 Age", min_value=1, max_value=120, value=21, step=1)
            email = st.text_input("📧 Email Address", placeholder="aarav@example.com")

        pin = st.text_input("🔐 Set 4-Digit PIN", type="password", max_chars=4, placeholder="••••")
        submitted = st.form_submit_button("🚀 Create My Account")

    if submitted:
        if age < 18:
            st.error("❌ Eligibility Error: You must be at least 18 years old to open an account.")
        elif not (pin.isdigit() and len(pin) == 4):
            st.error("❌ Security Error: PIN must be exactly 4 numeric digits.")
        elif not name.strip() or not phone.strip() or not email.strip():
            st.error("⚠️ Please fill out all required fields.")
        else:
            data = Bank.load_data()
            info = {
                "name": name.strip(),
                "age": int(age),
                "phone": phone.strip(),
                "email": email.strip(),
                "pin": int(pin),
                "accountNo": Bank.generate_account(),
                "balance": 0,
                "created_at": datetime.now().strftime("%d %b %Y"),
            }
            data.append(info)
            Bank.save_data(data)
            st.balloons()
            st.success("🎉 Congratulations! Your NeoBank account is ready.")
            st.warning(f"🔑 **Important:** Copy and save your Account ID: **`{info['accountNo']}`**")
            render_virtual_card(info)


# --- 2. DEPOSIT MONEY ---
elif menu == "💰 Deposit Money":
    st.markdown("### 💰 Instant Deposit")
    st.caption("Maximum single deposit limit: ₹10,000")

    with st.form("deposit_form"):
        col1, col2 = st.columns(2)
        with col1:
            acc_no = st.text_input("🪪 Account Number", placeholder="e.g. 4a@9Z1")
        with col2:
            pin = st.text_input("🔐 4-Digit PIN", type="password", max_chars=4, placeholder="••••")

        amount = st.number_input("💵 Deposit Amount (₹)", min_value=1, max_value=50000, value=500, step=100)
        submitted = st.form_submit_button("➕ Deposit Funds")

    if submitted:
        if not pin.isdigit():
            st.error("❌ PIN must contain numbers only.")
        else:
            user, data = Bank.find_user(acc_no.strip(), int(pin))
            if not user:
                st.error("❌ Invalid Account Number or PIN.")
            elif amount > 10000:
                st.warning("⚠️ Limit Exceeded: You can only deposit up to ₹10,000 per transaction.")
            else:
                user["balance"] += amount
                Bank.save_data(data)
                st.toast("Deposit Successful!", icon="💰")
                st.success(f"✅ **₹{amount:,}** credited to your account!")
                render_virtual_card(user)


# --- 3. WITHDRAW MONEY ---
elif menu == "💸 Withdraw Money":
    st.markdown("### 💸 Quick Cash Withdrawal")

    with st.form("withdraw_form"):
        col1, col2 = st.columns(2)
        with col1:
            acc_no = st.text_input("🪪 Account Number", placeholder="e.g. 4a@9Z1")
        with col2:
            pin = st.text_input("🔐 4-Digit PIN", type="password", max_chars=4, placeholder="••••")

        amount = st.number_input("💵 Withdrawal Amount (₹)", min_value=1, value=500, step=100)
        submitted = st.form_submit_button("➖ Withdraw Funds")

    if submitted:
        if not pin.isdigit():
            st.error("❌ PIN must contain numbers only.")
        else:
            user, data = Bank.find_user(acc_no.strip(), int(pin))
            if not user:
                st.error("❌ Invalid Account Number or PIN.")
            elif user["balance"] < amount:
                st.error(f"❌ Insufficient Balance! Your current balance is ₹{user['balance']:,}.")
            else:
                user["balance"] -= amount
                Bank.save_data(data)
                st.toast("Withdrawal Complete!", icon="💸")
                st.success(f"✅ **₹{amount:,}** withdrawn successfully!")
                render_virtual_card(user)


# --- 4. ACCOUNT DETAILS ---
elif menu == "🪪 Account Details":
    st.markdown("### 🪪 Account Dashboard & Statement")

    with st.form("details_form"):
        col1, col2 = st.columns(2)
        with col1:
            acc_no = st.text_input("🪪 Account Number", placeholder="e.g. 4a@9Z1")
        with col2:
            pin = st.text_input("🔐 4-Digit PIN", type="password", max_chars=4, placeholder="••••")
        submitted = st.form_submit_button("🔍 View Account")

    if submitted:
        if not pin.isdigit():
            st.error("❌ Invalid PIN format.")
        else:
            user, _ = Bank.find_user(acc_no.strip(), int(pin))
            if not user:
                st.error("❌ Account not found or incorrect PIN.")
            else:
                render_virtual_card(user)
                c1, c2, c3 = st.columns(3)
                c1.metric("🎂 Age", f"{user['age']} yrs")
                c2.metric("📱 Phone", user["phone"])
                c3.metric("📅 Status", "Active 🟢")
                st.info(f"📧 **Registered Email:** {user['email']}")


# --- 5. UPDATE PROFILE ---
elif menu == "⚙️ Update Profile":
    st.markdown("### ⚙️ Update Personal Details")
    st.caption("Account Number and Balance cannot be modified manually. Leave fields blank to keep existing values.")

    with st.form("update_form"):
        col1, col2 = st.columns(2)
        with col1:
            acc_no = st.text_input("🪪 Account Number *")
        with col2:
            pin = st.text_input("🔐 Current 4-Digit PIN *", type="password", max_chars=4)

        st.markdown("---")
        c1, c2 = st.columns(2)
        with c1:
            new_name = st.text_input("👤 New Name")
            new_phone = st.text_input("📱 New Phone Number")
        with c2:
            new_age = st.text_input("🎂 New Age")
            new_email = st.text_input("📧 New Email")

        submitted = st.form_submit_button("💾 Save Changes")

    if submitted:
        if not pin.isdigit():
            st.error("❌ Invalid PIN format.")
        else:
            user, data = Bank.find_user(acc_no.strip(), int(pin))
            if not user:
                st.error("❌ Invalid Account Number or PIN.")
            else:
                if new_name.strip():
                    user["name"] = new_name.strip()
                if new_age.strip().isdigit() and int(new_age) >= 18:
                    user["age"] = int(new_age)
                if new_phone.strip():
                    user["phone"] = new_phone.strip()
                if new_email.strip():
                    user["email"] = new_email.strip()

                Bank.save_data(data)
                st.success("✅ Profile updated successfully!")
                render_virtual_card(user)


# --- 6. DELETE ACCOUNT ---
elif menu == "🗑️ Delete Account":
    st.markdown("### 🗑️ Close Bank Account")
    st.warning("⚠️ Warning: This action is permanent and cannot be undone.")

    with st.form("delete_form"):
        col1, col2 = st.columns(2)
        with col1:
            acc_no = st.text_input("🪪 Account Number")
        with col2:
            pin = st.text_input("🔐 4-Digit PIN", type="password", max_chars=4)
        confirm = st.checkbox("I confirm that I want to permanently delete this account.")
        submitted = st.form_submit_button("🚨 Permanently Delete Account")

    if submitted:
        if not confirm:
            st.warning("⚠️ Please check the confirmation box before deleting.")
        elif not pin.isdigit():
            st.error("❌ Invalid PIN format.")
        else:
            user, data = Bank.find_user(acc_no.strip(), int(pin))
            if not user:
                st.error("❌ Account not found or incorrect PIN.")
            else:
                data.remove(user)
                Bank.save_data(data)
                st.success("🗑️ Your account has been permanently closed.")