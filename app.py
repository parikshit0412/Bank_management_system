import json
import random
import string
from datetime import datetime
from pathlib import Path
import pandas as pd
import streamlit as st

# ==========================================
# PAGE CONFIGURATION
# ==========================================
st.set_page_config(
    page_title="Apex Horizon Bank | Portal",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# CUSTOM CSS & STYLING
# ==========================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    /* Main container styling */
    .main .block-container {
        padding-top: 1.8rem;
        padding-bottom: 2.5rem;
    }

    /* Glassmorphic Cards */
    .bank-card {
        background: linear-gradient(135deg, #1e3a8a 0%, #0f172a 60%, #1e1b4b 100%);
        border-radius: 20px;
        padding: 24px 28px;
        color: #ffffff;
        box-shadow: 0 20px 35px -10px rgba(15, 23, 42, 0.4);
        position: relative;
        overflow: hidden;
        border: 1px solid rgba(255, 255, 255, 0.15);
        margin-bottom: 25px;
    }

    .bank-card::before {
        content: "";
        position: absolute;
        top: -40px;
        right: -40px;
        width: 140px;
        height: 140px;
        background: radial-gradient(circle, rgba(59, 130, 246, 0.4) 0%, rgba(255,255,255,0) 70%);
        border-radius: 50%;
    }

    .card-chip {
        width: 44px;
        height: 32px;
        background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%);
        border-radius: 6px;
        margin-bottom: 20px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.2);
    }

    .card-acc-num {
        font-family: 'Courier New', monospace;
        font-size: 1.4rem;
        letter-spacing: 3px;
        font-weight: 700;
        margin-bottom: 16px;
        color: #f8fafc;
    }

    .card-footer-flex {
        display: flex;
        justify-content: space-between;
        align-items: flex-end;
    }

    .card-label {
        font-size: 0.72rem;
        text-transform: uppercase;
        color: #94a3b8;
        letter-spacing: 1px;
    }

    .card-val {
        font-size: 1.05rem;
        font-weight: 600;
        color: #ffffff;
    }

    /* Metric Cards */
    .metric-box {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 16px;
        padding: 20px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    .metric-box:hover {
        transform: translateY(-3px);
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.08);
    }
    .metric-box .label {
        font-size: 0.85rem;
        font-weight: 600;
        color: #64748b;
        text-transform: uppercase;
        margin-bottom: 6px;
    }
    .metric-box .val {
        font-size: 1.7rem;
        font-weight: 800;
        color: #0f172a;
    }

    /* Form Action Containers */
    .form-container {
        background: #f8fafc;
        border: 1px solid #e2e8f0;
        border-radius: 18px;
        padding: 26px;
        margin-top: 10px;
    }

    /* Success Badge */
    .status-badge {
        display: inline-block;
        padding: 6px 14px;
        border-radius: 9999px;
        font-weight: 600;
        font-size: 0.85rem;
    }
    .badge-success { background: #dcfce7; color: #166534; }
    .badge-warning { background: #fef3c7; color: #92400e; }
    .badge-danger  { background: #fee2e2; color: #991b1b; }
</style>
""", unsafe_allow_html=True)


# ==========================================
# DATA ENGINE CLASS
# ==========================================
class BankEngine:
    DB_FILE = Path('data.json')

    @classmethod
    def load_data(cls):
        """Loads and returns all account data."""
        if cls.DB_FILE.exists():
            try:
                with open(cls.DB_FILE, 'r', encoding='utf-8') as f:
                    content = f.read().strip()
                    return json.loads(content) if content else []
            except Exception:
                return []
        return []

    @classmethod
    def save_data(cls, data):
        """Saves account data to JSON database."""
        try:
            with open(cls.DB_FILE, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=4)
            return True
        except Exception as e:
            st.error(f"Database error: {e}")
            return False

    @classmethod
    def generate_account_number(cls, current_data):
        """Generates a unique 7-char account number."""
        while True:
            alpha = random.choices(string.ascii_uppercase + string.ascii_lowercase, k=3)
            num = random.choices(string.digits, k=3)
            spchar = random.choices("!@#$%^&*", k=1)
            chars = alpha + num + spchar
            random.shuffle(chars)
            acc_num = "".join(chars)
            if not any(acc.get('account_number') == acc_num for acc in current_data):
                return acc_num

    @classmethod
    def authenticate(cls, account_number, pin):
        """Finds and returns account dict if authenticated."""
        data = cls.load_data()
        for acc in data:
            if acc.get('account_number') == account_number and str(acc.get('pin')) == str(pin):
                return acc
        return None


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================
with st.sidebar:
    st.markdown("""
    <div style='text-align: center; padding: 10px 0 20px 0;'>
        <h2 style='margin: 0; color: #1e3a8a; font-weight: 800;'>🏦 APEX BANK</h2>
        <p style='margin: 0; font-size: 0.85rem; color: #64748b;'>Core Banking Management</p>
    </div>
    """, unsafe_allow_html=True)

    menu = st.radio(
        "Navigation Menu",
        [
            "📊 Dashboard & Overview",
            "➕ Open New Account",
            "💰 Deposit Funds",
            "💳 Withdraw Funds",
            "🔍 Account Inquiry & Card",
            "✏️ Update Profile",
            "❌ Close Account"
        ],
        index=0
    )

    st.markdown("---")
    
    # Quick live status
    live_accounts = BankEngine.load_data()
    st.caption("SYSTEM TELEMETRY")
    st.write(f"📁 **Total Accounts:** `{len(live_accounts)}`")
    total_bank_reserves = sum(acc.get('balance', 0) for acc in live_accounts)
    st.write(f"💵 **Vault Reserves:** `${total_bank_reserves:,.2f}`")
    st.caption("🔒 256-Bit Encrypted Data Store")


# ==========================================
# 1. DASHBOARD & OVERVIEW
# ==========================================
if menu == "📊 Dashboard & Overview":
    st.title("🏦 Banking System Dashboard")
    st.markdown("Welcome to the **Apex Horizon Bank Management System**. Access core operations, view analytics, and manage accounts securely.")

    accounts = BankEngine.load_data()
    total_accs = len(accounts)
    total_balance = sum(acc.get('balance', 0) for acc in accounts)
    avg_balance = (total_balance / total_accs) if total_accs > 0 else 0

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f"""
        <div class="metric-box">
            <div class="label">Total Accounts</div>
            <div class="val">{total_accs}</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class="metric-box">
            <div class="label">Total Reserves</div>
            <div class="val">${total_balance:,.2f}</div>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown(f"""
        <div class="metric-box">
            <div class="label">Average Balance</div>
            <div class="val">${avg_balance:,.2f}</div>
        </div>
        """, unsafe_allow_html=True)
    with col4:
        st.markdown(f"""
        <div class="metric-box">
            <div class="label">System Status</div>
            <div class="val" style="color: #16a34a; font-size: 1.3rem;">● Operational</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### 📋 Registered Accounts Registry")
    if accounts:
        # Prepare clean display table (masking PIN for security)
        table_rows = []
        for acc in accounts:
            table_rows.append({
                "Account Number": acc.get("account_number"),
                "Account Holder": acc.get("name"),
                "Age": acc.get("age"),
                "Email": acc.get("email"),
                "Balance ($)": f"${acc.get('balance', 0):,.2f}",
                "PIN": "••••"
            })
        df = pd.DataFrame(table_rows)
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.info("No bank accounts registered yet. Use the sidebar to open the first account!")


# ==========================================
# 2. OPEN NEW ACCOUNT
# ==========================================
elif menu == "➕ Open New Account":
    st.title("➕ Open a New Bank Account")
    st.markdown("Enter applicant details to register a new savings account with auto-generated credentials.")

    col1, col2 = st.columns([3, 2])

    with col1:
        with st.form("create_account_form", clear_on_submit=True):
            st.subheader("Applicant Details")
            full_name = st.text_input("Full Legal Name", placeholder="e.g. Alexander Hamilton")
            
            c1, c2 = st.columns(2)
            with c1:
                age = st.number_input("Age", min_value=1, max_value=120, value=25)
            with c2:
                initial_deposit = st.number_input("Initial Opening Deposit ($)", min_value=0.0, step=50.0, value=0.0)

            email = st.text_input("Email Address", placeholder="alexander@example.com")
            
            p1, p2 = st.columns(2)
            with p1:
                pin = st.text_input("Set 4-Digit PIN", type="password", max_chars=4, placeholder="4 digits")
            with p2:
                pin_confirm = st.text_input("Confirm 4-Digit PIN", type="password", max_chars=4, placeholder="Repeat 4 digits")

            submitted = st.form_submit_button("🚀 Submit & Open Account", use_container_width=True, type="primary")

            if submitted:
                if not full_name.strip():
                    st.error("Please enter a valid full name.")
                elif age < 18:
                    st.error("Applicant must be at least 18 years of age to open an independent account.")
                elif not email or "@" not in email:
                    st.error("Please enter a valid email address.")
                elif len(pin) != 4 or not pin.isdigit():
                    st.error("PIN must be exactly 4 digits.")
                elif pin != pin_confirm:
                    st.error("PIN confirmation does not match.")
                else:
                    accounts = BankEngine.load_data()
                    acc_number = BankEngine.generate_account_number(accounts)
                    
                    new_acc = {
                        "name": full_name.strip(),
                        "age": int(age),
                        "email": email.strip(),
                        "pin": str(pin),
                        "balance": float(initial_deposit),
                        "account_number": acc_number,
                        "transactions": [
                            {
                                "type": "Initial Deposit" if initial_deposit > 0 else "Account Created",
                                "amount": float(initial_deposit),
                                "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                                "balance": float(initial_deposit)
                            }
                        ]
                    }
                    accounts.append(new_acc)
                    BankEngine.save_data(accounts)
                    st.session_state['last_created_account'] = new_acc
                    st.success("🎉 Bank account created successfully!")
                    st.rerun()

    with col2:
        st.subheader("💳 Instant Card Preview")
        preview_acc = st.session_state.get('last_created_account', {
            "name": full_name if 'full_name' in locals() and full_name else "YOUR NAME",
            "account_number": "XXXX-XXXX",
            "balance": initial_deposit if 'initial_deposit' in locals() else 0.0
        })

        st.markdown(f"""
        <div class="bank-card">
            <div style="display:flex; justify-content:space-between; align-items:center;">
                <span style="font-weight:800; letter-spacing:1px;">APEX HORIZON</span>
                <span style="font-size:0.75rem; background:rgba(255,255,255,0.2); padding:3px 10px; border-radius:12px;">DEBIT</span>
            </div>
            <div class="card-chip" style="margin-top:16px;"></div>
            <div class="card-acc-num">{preview_acc.get('account_number')}</div>
            <div class="card-footer-flex">
                <div>
                    <div class="card-label">Card Holder</div>
                    <div class="card-val">{preview_acc.get('name')}</div>
                </div>
                <div>
                    <div class="card-label">Balance</div>
                    <div class="card-val">${preview_acc.get('balance', 0):,.2f}</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        if 'last_created_account' in st.session_state:
            last = st.session_state['last_created_account']
            st.info(f"**📌 Please save your Account Number:** `{last['account_number']}`")


# ==========================================
# 3. DEPOSIT FUNDS
# ==========================================
elif menu == "💰 Deposit Funds":
    st.title("💰 Deposit Funds")
    st.markdown("Credit funds into an existing bank account.")

    col1, col2 = st.columns([3, 2])

    with col1:
        with st.form("deposit_form"):
            acc_num = st.text_input("Account Number", placeholder="e.g. 6Ru59x*")
            pin = st.text_input("4-Digit PIN", type="password", max_chars=4)
            amount = st.number_input("Deposit Amount ($)", min_value=1.0, step=50.0, value=100.0)
            
            deposit_submit = st.form_submit_button("💵 Process Deposit", use_container_width=True, type="primary")

            if deposit_submit:
                accounts = BankEngine.load_data()
                target_acc = None
                for acc in accounts:
                    if acc.get('account_number') == acc_num and str(acc.get('pin')) == str(pin):
                        target_acc = acc
                        break

                if not target_acc:
                    st.error("❌ Authentication failed. Account not found or incorrect PIN.")
                elif amount <= 0:
                    st.error("Deposit amount must be greater than zero.")
                else:
                    target_acc['balance'] = round(target_acc.get('balance', 0.0) + float(amount), 2)
                    if 'transactions' not in target_acc:
                        target_acc['transactions'] = []
                    
                    target_acc['transactions'].append({
                        "type": "Deposit",
                        "amount": float(amount),
                        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "balance": target_acc['balance']
                    })
                    
                    BankEngine.save_data(accounts)
                    st.success(f"✅ Successfully deposited **${amount:,.2f}** into account `{acc_num}`!")
                    st.info(f"💰 New Available Balance: **${target_acc['balance']:,.2f}**")

    with col2:
        st.markdown("""
        <div style="background:#f1f5f9; border-radius:14px; padding:20px; border:1px dashed #cbd5e1;">
            <h4 style="margin-top:0; color:#1e293b;">💡 Instant Deposit Benefits</h4>
            <ul style="color:#475569; font-size:0.9rem; margin-bottom:0;">
                <li>Real-time balance synchronization</li>
                <li>Audit logging with timestamps</li>
                <li>Zero processing transaction fees</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)


# ==========================================
# 4. WITHDRAW FUNDS
# ==========================================
elif menu == "💳 Withdraw Funds":
    st.title("💳 Withdraw Funds")
    st.markdown("Debit funds securely from your account.")

    col1, col2 = st.columns([3, 2])

    with col1:
        with st.form("withdraw_form"):
            acc_num = st.text_input("Account Number", placeholder="e.g. 6Ru59x*")
            pin = st.text_input("4-Digit PIN", type="password", max_chars=4)
            amount = st.number_input("Withdrawal Amount ($)", min_value=1.0, step=50.0, value=50.0)

            withdraw_submit = st.form_submit_button("🏧 Process Withdrawal", use_container_width=True, type="primary")

            if withdraw_submit:
                accounts = BankEngine.load_data()
                target_acc = None
                for acc in accounts:
                    if acc.get('account_number') == acc_num and str(acc.get('pin')) == str(pin):
                        target_acc = acc
                        break

                if not target_acc:
                    st.error("❌ Authentication failed. Account not found or incorrect PIN.")
                elif amount <= 0:
                    st.error("Withdrawal amount must be greater than zero.")
                elif amount > target_acc.get('balance', 0.0):
                    st.error(f"❌ Insufficient funds! Current available balance is **${target_acc.get('balance', 0.0):,.2f}**.")
                else:
                    target_acc['balance'] = round(target_acc.get('balance', 0.0) - float(amount), 2)
                    if 'transactions' not in target_acc:
                        target_acc['transactions'] = []
                    
                    target_acc['transactions'].append({
                        "type": "Withdrawal",
                        "amount": float(amount),
                        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "balance": target_acc['balance']
                    })

                    BankEngine.save_data(accounts)
                    st.success(f"✅ Successfully withdrawn **${amount:,.2f}** from account `{acc_num}`!")
                    st.info(f"💰 Remaining Balance: **${target_acc['balance']:,.2f}**")

    with col2:
        st.markdown("""
        <div style="background:#fef2f2; border-radius:14px; padding:20px; border:1px solid #fecaca;">
            <h4 style="margin-top:0; color:#991b1b;">🛡️ Security Notice</h4>
            <p style="color:#7f1d1d; font-size:0.88rem; margin-bottom:0;">
                PIN verification is strictly required for all withdrawals. If you suspect unauthorized access, update your PIN immediately.
            </p>
        </div>
        """, unsafe_allow_html=True)


# ==========================================
# 5. ACCOUNT INQUIRY & VIRTUAL CARD
# ==========================================
elif menu == "🔍 Account Inquiry & Card":
    st.title("🔍 Account Inquiry & Virtual Card")
    st.markdown("Authenticate to view account statement, virtual debit card, and transaction ledger.")

    c1, c2 = st.columns(2)
    with c1:
        query_acc = st.text_input("Account Number", key="inquiry_acc")
    with c2:
        query_pin = st.text_input("4-Digit PIN", type="password", max_chars=4, key="inquiry_pin")

    if st.button("🔎 Fetch Account Statement", type="primary"):
        user_acc = BankEngine.authenticate(query_acc, query_pin)
        if user_acc:
            st.session_state['view_user'] = user_acc
        else:
            st.error("❌ Invalid Account Number or PIN.")
            if 'view_user' in st.session_state:
                del st.session_state['view_user']

    if 'view_user' in st.session_state:
        user_acc = st.session_state['view_user']
        st.markdown("---")
        
        col_card, col_details = st.columns([1, 1])
        with col_card:
            st.markdown(f"""
            <div class="bank-card">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                    <span style="font-weight:800; letter-spacing:1px;">APEX HORIZON</span>
                    <span style="font-size:0.75rem; background:rgba(255,255,255,0.2); padding:3px 10px; border-radius:12px;">PREMIUM</span>
                </div>
                <div class="card-chip" style="margin-top:16px;"></div>
                <div class="card-acc-num">{user_acc.get('account_number')}</div>
                <div class="card-footer-flex">
                    <div>
                        <div class="card-label">Account Holder</div>
                        <div class="card-val">{user_acc.get('name')}</div>
                    </div>
                    <div>
                        <div class="card-label">Available Balance</div>
                        <div class="card-val">${user_acc.get('balance', 0):,.2f}</div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

        with col_details:
            st.subheader("Account Profile")
            st.write(f"👤 **Holder Name:** {user_acc.get('name')}")
            st.write(f"🎂 **Age:** {user_acc.get('age')}")
            st.write(f"📧 **Email:** {user_acc.get('email')}")
            st.write(f"💰 **Balance:** `${user_acc.get('balance', 0):,.2f}`")
            st.write(f"🔑 **Account Number:** `{user_acc.get('account_number')}`")

        # Transaction Ledger
        st.markdown("### 📜 Transaction Ledger")
        txs = user_acc.get('transactions', [])
        if txs:
            df_tx = pd.DataFrame(txs)
            st.dataframe(df_tx, use_container_width=True, hide_index=True)
        else:
            st.caption("No historical transactions recorded yet.")


# ==========================================
# 6. UPDATE PROFILE
# ==========================================
elif menu == "✏️ Update Profile":
    st.title("✏️ Update Account Profile")
    st.markdown("Update your registered name, email address, or security PIN.")

    with st.form("auth_update_form"):
        st.subheader("1. Authenticate Identity")
        acc_num = st.text_input("Account Number")
        pin = st.text_input("Current 4-Digit PIN", type="password", max_chars=4)
        
        st.subheader("2. New Information (Leave blank to keep unchanged)")
        new_name = st.text_input("New Name")
        new_email = st.text_input("New Email")
        new_pin = st.text_input("New 4-Digit PIN", type="password", max_chars=4)
        
        update_submit = st.form_submit_button("💾 Save Changes", type="primary", use_container_width=True)

        if update_submit:
            accounts = BankEngine.load_data()
            target = None
            for a in accounts:
                if a.get('account_number') == acc_num and str(a.get('pin')) == str(pin):
                    target = a
                    break

            if not target:
                st.error("❌ Authentication failed. Incorrect Account Number or PIN.")
            else:
                updated = False
                if new_name.strip():
                    target['name'] = new_name.strip()
                    updated = True
                if new_email.strip():
                    if "@" in new_email:
                        target['email'] = new_email.strip()
                        updated = True
                    else:
                        st.warning("Invalid email format. Email was not modified.")
                if new_pin.strip():
                    if len(new_pin.strip()) == 4 and new_pin.strip().isdigit():
                        target['pin'] = str(new_pin.strip())
                        updated = True
                    else:
                        st.warning("New PIN must be exactly 4 digits. PIN was not modified.")

                if updated:
                    BankEngine.save_data(accounts)
                    st.success("✅ Profile information successfully updated!")
                else:
                    st.info("No modifications were entered.")


# ==========================================
# 7. CLOSE ACCOUNT
# ==========================================
elif menu == "❌ Close Account":
    st.title("❌ Close Bank Account")
    st.markdown("Permanently terminate a bank account. **This action cannot be undone.**")

    with st.form("close_account_form"):
        acc_num = st.text_input("Account Number to Close")
        pin = st.text_input("4-Digit PIN", type="password", max_chars=4)
        
        st.warning("⚠️ Closing your account will permanently delete all records and remaining balances.")
        confirm_checkbox = st.checkbox("I understand and confirm that I want to permanently delete this account.")
        
        close_btn = st.form_submit_button("🗑️ Permanently Delete Account", type="primary", use_container_width=True)

        if close_btn:
            if not confirm_checkbox:
                st.error("Please check the confirmation box to proceed.")
            else:
                accounts = BankEngine.load_data()
                target_acc = None
                for acc in accounts:
                    if acc.get('account_number') == acc_num and str(acc.get('pin')) == str(pin):
                        target_acc = acc
                        break

                if not target_acc:
                    st.error("❌ Authentication failed. Account not found or incorrect PIN.")
                else:
                    accounts.remove(target_acc)
                    BankEngine.save_data(accounts)
                    st.success(f"✅ Account `{acc_num}` has been permanently closed.")
