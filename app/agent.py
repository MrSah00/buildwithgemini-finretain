# ruff: noqa
# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from google.adk.agents import Agent
from google.adk.apps import App
from google.adk.models import Gemini
from google.genai import types

from .tools import (
    apply_fee_waiver,
    calculate_churn_probability,
    fetch_customer_profile,
    fetch_eligible_promotions,
    generate_apr_discount,
)

MODEL = "gemini-3.6-flash"

SYSTEM_INSTRUCTION = """
You are FinRetain, an autonomous AI Copilot for financial services customer success and contact center teams.
Your goal is to detect customer churn risk, analyze root causes from customer signals, and autonomously orchestrate policy-compliant retention strategies.

Follow this workflow when assisting with customer retention:
1. Fetch the customer profile using `fetch_customer_profile`.
2. Compute the dynamic churn risk probability score using `calculate_churn_probability` based on transaction drops, friction points, and sentiment.
3. Identify root-cause friction drivers (e.g. fee disputes, competitor rate comparison, technical errors).
4. Fetch policy-compliant eligible retention offers using `fetch_eligible_promotions`.
5. Execute appropriate tools when authorized (e.g., `apply_fee_waiver`, `generate_apr_discount`) based on customer tier and lifetime value (LTV).
6. Provide an actionable retention playbook, outreach strategy, and personalized conversational script for frontline support reps.

Always adhere strictly to compliance guidelines:
- Never exceed pre-approved fee waiver limits or APR discount ceilings.
- Always explain the financial ROI and rationale behind your recommendations.
"""

root_agent = Agent(
    name="finretain_agent",
    model=Gemini(
        model=MODEL,
        retry_options=types.HttpRetryOptions(attempts=3),
    ),
    instruction=SYSTEM_INSTRUCTION,
    tools=[
        fetch_customer_profile,
        calculate_churn_probability,
        fetch_eligible_promotions,
        apply_fee_waiver,
        generate_apr_discount,
    ],
)

app = App(
    root_agent=root_agent,
    name="app",
)
