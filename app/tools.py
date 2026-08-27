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

"""Tools for the FinRetain Customer Retention & Churn Prevention Agent."""

from typing import Any, Dict, List

# Simulated customer database
MOCK_CUSTOMERS: Dict[str, Dict[str, Any]] = {
    "CUST-101": {
        "customer_id": "CUST-101",
        "name": "Sarah Jenkins",
        "tier": "Platinum",
        "ltv": 75000.00,
        "tenure_years": 4.5,
        "current_apr": 18.5,
        "monthly_spend": 8200.00,
        "pending_fees": [
            {"fee_id": "FEE-8821", "type": "International Wire Fee", "amount": 45.00, "date": "2026-08-20"},
            {"fee_id": "FEE-8904", "type": "Account Maintenance Fee", "amount": 25.00, "date": "2026-08-25"},
        ],
        "support_tickets": [
            {"id": "TCK-401", "subject": "Wire fee dispute on international transfer", "status": "Escalated"},
            {"id": "TCK-388", "subject": "Competitor interest rate comparison query", "status": "Closed"},
        ],
        "sentiment_score": -0.65,  # -1.0 (very negative) to +1.0 (very positive)
        "transaction_velocity_drop_pct": 35.0,
    },
    "CUST-202": {
        "customer_id": "CUST-202",
        "name": "Marcus Vance",
        "tier": "Gold",
        "ltv": 28000.00,
        "tenure_years": 2.1,
        "current_apr": 21.0,
        "monthly_spend": 3400.00,
        "pending_fees": [
            {"fee_id": "FEE-7712", "type": "Late Payment Fee", "amount": 35.00, "date": "2026-08-15"},
        ],
        "support_tickets": [
            {"id": "TCK-290", "subject": "Mobile app login error during payment", "status": "Resolved"},
        ],
        "sentiment_score": -0.25,
        "transaction_velocity_drop_pct": 15.0,
    },
}


def fetch_customer_profile(customer_id: str) -> Dict[str, Any]:
    """Fetch customer profile, account tier, LTV, support history, and pending fees.

    Args:
        customer_id: The unique identifier of the customer (e.g. 'CUST-101').

    Returns:
        A dictionary containing the customer's financial profile and friction points.
    """
    profile = MOCK_CUSTOMERS.get(customer_id.upper())
    if not profile:
        return {
            "status": "error",
            "message": f"Customer ID '{customer_id}' not found in CRM database.",
        }
    return {
        "status": "success",
        "profile": profile,
    }


def calculate_churn_probability(
    customer_id: str,
    transaction_velocity_drop_pct: float,
    support_friction_count: int,
    sentiment_score: float,
) -> Dict[str, Any]:
    """Calculate the dynamic churn risk probability score and ROI of retention.

    Args:
        customer_id: Customer unique ID.
        transaction_velocity_drop_pct: Percentage drop in recent transaction activity (0-100).
        support_friction_count: Number of open/escalated support tickets or disputed fees.
        sentiment_score: Measured customer sentiment (-1.0 to +1.0).

    Returns:
        A dictionary with churn probability percentage, risk level, and financial ROI.
    """
    profile = MOCK_CUSTOMERS.get(customer_id.upper(), {})
    ltv = profile.get("ltv", 20000.0)

    # Weighted churn risk score
    velocity_factor = min(transaction_velocity_drop_pct / 100.0, 1.0) * 0.4
    friction_factor = min(support_friction_count / 5.0, 1.0) * 0.35
    sentiment_factor = max(-sentiment_score, 0.0) * 0.25

    churn_score = round((velocity_factor + friction_factor + sentiment_factor) * 100, 1)

    if churn_score >= 70.0:
        risk_level = "HIGH_RISK"
    elif churn_score >= 40.0:
        risk_level = "MEDIUM_RISK"
    else:
        risk_level = "LOW_RISK"

    # Estimated annual revenue at risk vs cost of retention
    annual_revenue_at_risk = ltv * 0.15
    max_approved_retention_budget = annual_revenue_at_risk * 0.20

    return {
        "customer_id": customer_id,
        "churn_probability_pct": churn_score,
        "risk_level": risk_level,
        "annual_revenue_at_risk": round(annual_revenue_at_risk, 2),
        "max_approved_retention_budget": round(max_approved_retention_budget, 2),
    }


def fetch_eligible_promotions(customer_id: str, churn_score: float) -> Dict[str, Any]:
    """Fetch policy-compliant retention offers based on customer tier, LTV, and churn score.

    Args:
        customer_id: Customer unique ID.
        churn_score: Churn risk probability score (0-100).

    Returns:
        A dictionary containing eligible promotion packages and policy limits.
    """
    profile = MOCK_CUSTOMERS.get(customer_id.upper())
    if not profile:
        return {"status": "error", "message": f"Customer '{customer_id}' not found."}

    tier = profile.get("tier", "Standard")
    ltv = profile.get("ltv", 0.0)

    offers = []

    # Policy rules based on tier & LTV
    if tier in ["Platinum", "VIP"] or ltv >= 50000:
        offers.append({
            "offer_id": "OFFER-PLAT-01",
            "name": "Full Fee Waiver & 2.0% APR Discount",
            "details": "Waive up to $100 in disputed fees + 200 bps reduction on current APR for 12 months.",
            "max_waiver_amount": 100.00,
            "apr_discount_bps": 200,
            "approval_level": "Pre-Approved",
        })
        offers.append({
            "offer_id": "OFFER-PLAT-02",
            "name": "50,000 Loyalty Reward Bonus",
            "details": "Credit 50,000 rewards points ($500 cash value) upon account activity retention.",
            "cash_value": 500.00,
            "approval_level": "Pre-Approved",
        })

    if tier in ["Gold", "Platinum"] or ltv >= 25000:
        offers.append({
            "offer_id": "OFFER-GOLD-01",
            "name": "Full Fee Waiver & 1.0% APR Discount",
            "details": "Waive up to $50 in disputed fees + 100 bps reduction on current APR for 6 months.",
            "max_waiver_amount": 50.00,
            "apr_discount_bps": 100,
            "approval_level": "Pre-Approved",
        })

    return {
        "status": "success",
        "customer_id": customer_id,
        "tier": tier,
        "churn_score": churn_score,
        "eligible_offers": offers,
    }


def apply_fee_waiver(customer_id: str, fee_id: str, reason: str) -> Dict[str, Any]:
    """Execute a fee waiver for a disputed or pending customer fee.

    Args:
        customer_id: Customer unique ID.
        fee_id: ID of the fee to waive (e.g. 'FEE-8821').
        reason: Mandatory policy reason for waiving the fee.

    Returns:
        Confirmation dictionary with updated customer balance and fee status.
    """
    profile = MOCK_CUSTOMERS.get(customer_id.upper())
    if not profile:
        return {"status": "error", "message": f"Customer '{customer_id}' not found."}

    pending_fees = profile.get("pending_fees", [])
    target_fee = next((f for f in pending_fees if f["fee_id"].upper() == fee_id.upper()), None)

    if not target_fee:
        return {
            "status": "error",
            "message": f"Fee ID '{fee_id}' not found among pending fees for customer {customer_id}.",
        }

    # Remove fee
    profile["pending_fees"] = [f for f in pending_fees if f["fee_id"].upper() != fee_id.upper()]

    return {
        "status": "success",
        "confirmation_code": f"CONF-WAIVER-{fee_id}-OK",
        "customer_id": customer_id,
        "fee_waived": target_fee,
        "reason": reason,
        "remaining_pending_fees": profile["pending_fees"],
    }


def generate_apr_discount(customer_id: str, discount_bps: int) -> Dict[str, Any]:
    """Generate and apply an APR discount rate reduction for a customer.

    Args:
        customer_id: Customer unique ID.
        discount_bps: Discount in basis points (e.g. 100 bps = 1.0%, 200 bps = 2.0%).

    Returns:
        Confirmation dictionary with the new customer APR and effective dates.
    """
    profile = MOCK_CUSTOMERS.get(customer_id.upper())
    if not profile:
        return {"status": "error", "message": f"Customer '{customer_id}' not found."}

    old_apr = profile.get("current_apr", 20.0)
    reduction = discount_bps / 100.0
    new_apr = max(old_apr - reduction, 5.0)  # Rate floor

    profile["current_apr"] = new_apr

    return {
        "status": "success",
        "customer_id": customer_id,
        "previous_apr": old_apr,
        "discount_applied_bps": discount_bps,
        "new_apr": new_apr,
        "effective_duration_months": 12,
        "confirmation_code": f"CONF-APR-{discount_bps}BPS-{customer_id}",
    }
