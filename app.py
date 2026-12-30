!pip install -q gradio
import gradio as gr
import pandas as pd

# Mapping dictionary for readable sidebar summary
category_map = {
    0: "Clothing",
    1: "Electronics",
    2: "Food",
    3: "Grocery",
    4: "Travel",
}

# Prediction function using your trained Random Forest model (rf)
def check_fraud(amount, hour, cat, foreign, loc_mismatch, trust, velocity, age):
    input_df = pd.DataFrame(
        [[amount, hour, cat, foreign, loc_mismatch, trust, velocity, age]],
        columns=[
            "amount",
            "transaction_hour",
            "merchant_category",
            "foreign_transaction",
            "location_mismatch",
            "device_trust_score",
            "velocity_last_24h",
            "cardholder_age",
        ],
    )

    pred = rf.predict(input_df)[0]
    if pred == 1:
        status = "🚨 ALERT: Fraudulent Transaction Detected!"
    else:
        status = "✅ SAFE: Genuine Transaction"

    summary = (
        f"Amount: ${amount:,.2f} | Hour: {hour}:00\n"
        f"Foreign: {'Yes' if foreign == 1 else 'No'} | "
        f"Mismatch: {'Yes' if loc_mismatch == 1 else 'No'}\n"
        f"Trust Score: {trust} | 24h Velocity: {velocity}"
    )
    return status, summary

# Function to reset inputs and clear the result sidebar
def clear_inputs():
    return 150.0, 14, 0, 0, 0, 75, 2, 35, "", "Enter values and click Predict."

# Classic Orange Theme
orange_theme = gr.themes.Default(primary_hue="orange", secondary_hue="amber")

# Custom HTML for a sleek Home Page (Hero Banner + KPI Cards + Feature Grid)
home_html = """
<div style="font-family: 'Segoe UI', sans-serif; color: #1f2937;">

  <!-- HERO BANNER -->
  <div style="background: linear-gradient(135deg, #ea580c 0%, #f97316 60%, #fb923c 100%);
              padding: 32px; border-radius: 16px; color: white; margin-bottom: 24px;
              box-shadow: 0 10px 25px rgba(234, 88, 12, 0.25);">
    <div style="font-size: 13px; text-transform: uppercase; letter-spacing: 1.5px; opacity: 0.9; font-weight: 600;">
      Real-Time Anomaly & Risk Intelligence
    </div>
    <h1 style="margin: 8px 0 10px 0; font-size: 32px; font-weight: 800; color: white;">
      💳 Credit Card Fraud Detection System
    </h1>
    <p style="margin: 0; font-size: 16px; max-width: 720px; line-height: 1.5; opacity: 0.95;">
      Powered by a <strong>Random Forest Classifier</strong> trained to detect high-risk spending spikes,
      unusual transaction hours, device trust drops, and location mismatches before losses occur.
    </p>
  </div>

  <!-- 4 KPI METRIC CARDS -->
  <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 16px; margin-bottom: 24px;">

    <div style="background: #ffffff; border: 1px solid #fed7aa; border-top: 4px solid #f97316;
                border-radius: 12px; padding: 18px; box-shadow: 0 4px 12px rgba(0,0,0,0.04);">
      <div style="font-size: 12px; color: #6b7280; font-weight: 600; text-transform: uppercase;">Total Test Records</div>
      <div style="font-size: 28px; font-weight: 800; color: #111827; margin: 6px 0;">2,000</div>
      <div style="font-size: 12px; color: #ea580c;">Evaluated Transactions</div>
    </div>

    <div style="background: #ffffff; border: 1px solid #fed7aa; border-top: 4px solid #16a34a;
                border-radius: 12px; padding: 18px; box-shadow: 0 4px 12px rgba(0,0,0,0.04);">
      <div style="font-size: 12px; color: #6b7280; font-weight: 600; text-transform: uppercase;">Genuine Swipes (0)</div>
      <div style="font-size: 28px; font-weight: 800; color: #16a34a; margin: 6px 0;">1,969</div>
      <div style="font-size: 12px; color: #4b5563;">98.45% Normal Activity</div>
    </div>

    <div style="background: #ffffff; border: 1px solid #fed7aa; border-top: 4px solid #dc2626;
                border-radius: 12px; padding: 18px; box-shadow: 0 4px 12px rgba(0,0,0,0.04);">
      <div style="font-size: 12px; color: #6b7280; font-weight: 600; text-transform: uppercase;">Actual Fraud Cases (1)</div>
      <div style="font-size: 28px; font-weight: 800; color: #dc2626; margin: 6px 0;">31</div>
      <div style="font-size: 12px; color: #4b5563;">1.55% High-Risk Outliers</div>
    </div>

    <div style="background: #ffffff; border: 1px solid #fed7aa; border-top: 4px solid #f59e0b;
                border-radius: 12px; padding: 18px; box-shadow: 0 4px 12px rgba(0,0,0,0.04);">
      <div style="font-size: 12px; color: #6b7280; font-weight: 600; text-transform: uppercase;">Model Accuracy</div>
      <div style="font-size: 28px; font-weight: 800; color: #d97706; margin: 6px 0;">98.6%</div>
      <div style="font-size: 12px; color: #4b5563;">Random Forest Engine</div>
    </div>

  </div>

  <!-- 3 FEATURE CARDS -->
  <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 16px; margin-bottom: 12px;">

    <div style="background: #fff7ed; border: 1px solid #ffedd5; border-radius: 12px; padding: 18px;">
      <div style="font-size: 20px; margin-bottom: 6px;">🛡️</div>
      <div style="font-weight: 700; color: #9a3412; margin-bottom: 4px;">Multi-Feature Screening</div>
      <div style="font-size: 13px; color: #4b5563; line-height: 1.4;">
        Analyzes 8 behavioral signals including amount spikes, device trust, and 24-hour transaction velocity.
      </div>
    </div>

    <div style="background: #fff7ed; border: 1px solid #ffedd5; border-radius: 12px; padding: 18px;">
      <div style="font-size: 20px; margin-bottom: 6px;">🌍</div>
      <div style="font-weight: 700; color: #9a3412; margin-bottom: 4px;">Geo & Foreign Risk Flags</div>
      <div style="font-size: 13px; color: #4b5563; line-height: 1.4;">
        Detects cross-border transactions and billing-to-merchant location mismatches immediately.
      </div>
    </div>

    <div style="background: #fff7ed; border: 1px solid #ffedd5; border-radius: 12px; padding: 18px;">
      <div style="font-size: 20px; margin-bottom: 6px;">⚡</div>
      <div style="font-weight: 700; color: #9a3412; margin-bottom: 4px;">Instant Live Verification</div>
      <div style="font-size: 13px; color: #4b5563; line-height: 1.4;">
        Enter any new card swipe on the Prediction Page to classify it as Genuine or Fraud in milliseconds.
      </div>
    </div>

  </div>

</div>
"""

with gr.Blocks(theme=orange_theme, title="Credit Card Fraud Detection") as demo:
    with gr.Tabs() as tabs:
        # --- PAGE 1: BEAUTIFUL HOME PAGE ---
        with gr.Tab("🏠 Home Page", id="home_tab"):
            gr.HTML(home_html)

            with gr.Row():
                go_to_pred_btn = gr.Button(
                    "🚀 Launch Live Fraud Prediction →", variant="primary", size="lg"
                )

        # --- PAGE 2: PREDICTION PAGE WITH RESULT SIDEBAR ---
        with gr.Tab("🔍 Prediction Page", id="pred_tab"):
            gr.Markdown("## 🔍 Live Transaction Fraud Checker")
            gr.Markdown("Enter the transaction details below and click **Predict Transaction** to view the result in the right-hand panel.")

            with gr.Row():
                # LEFT AREA (Main Input Form)
                with gr.Column(scale=2):
                    with gr.Row():
                        with gr.Column():
                            amount = gr.Number(label="Transaction Amount ($)", value=150.0)
                            hour = gr.Slider(0, 23, step=1, label="Transaction Hour (0–23)", value=14)
                            cat = gr.Dropdown(
                                choices=[
                                    ("Clothing", 0),
                                    ("Electronics", 1),
                                    ("Food", 2),
                                    ("Grocery", 3),
                                    ("Travel", 4),
                                ],
                                label="Merchant Category",
                                value=0,
                            )
                            foreign = gr.Radio([0, 1], label="Foreign Transaction (0 = No, 1 = Yes)", value=0)

                        with gr.Column():
                            loc_mismatch = gr.Radio([0, 1], label="Location Mismatch (0 = No, 1 = Yes)", value=0)
                            trust = gr.Slider(0, 100, step=1, label="Device Trust Score", value=75)
                            velocity = gr.Number(label="Transactions in Last 24h (Velocity)", value=2)
                            age = gr.Number(label="Cardholder Age", value=35)

                    with gr.Row():
                        back_to_home_btn = gr.Button("← Back to Home")
                        clear_btn = gr.Button("Clear", variant="secondary")
                        submit_btn = gr.Button("Predict Transaction", variant="primary")

                # RIGHT SIDEBAR (Live Prediction Result Panel)
                with gr.Column(scale=1):
                    gr.Markdown("### 📋 Prediction Result")
                    result_output = gr.Textbox(
                        label="Status",
                        placeholder="Awaiting prediction...",
                        lines=2,
                        interactive=False,
                    )
                    details_output = gr.Textbox(
                        label="Checked Transaction Summary",
                        value="Enter values and click Predict.",
                        lines=4,
                        interactive=False,
                    )

            # Button actions
            submit_btn.click(
                fn=check_fraud,
                inputs=[amount, hour, cat, foreign, loc_mismatch, trust, velocity, age],
                outputs=[result_output, details_output],
            )

            clear_btn.click(
                fn=clear_inputs,
                inputs=None,
                outputs=[
                    amount, hour, cat, foreign, loc_mismatch,
                    trust, velocity, age, result_output, details_output
                ],
            )

    # Navigation click actions between pages
    go_to_pred_btn.click(
        fn=lambda: gr.Tabs(selected="pred_tab"), inputs=None, outputs=tabs
    )
    back_to_home_btn.click(
        fn=lambda: gr.Tabs(selected="home_tab"), inputs=None, outputs=tabs
    )

demo.launch(share=True)

