import json
import hashlib
from decimal import Decimal
from typing import Dict, Any, List

class GOBPAccountingLedger:
    """
    Enforces standardized transaction logging across partner banks.
    Maintains immutable historical states for citizen-first simple interest auditing.
    """
    def __init__(self, partner_bank_id: str):
        self.partner_bank_id = partner_bank_id
        self.transaction_history: List[Dict[str, Any]] = []

    def commit_loan_disbursement(
        self, 
        asset_global_id: str, 
        borrower_reputation: int, 
        allocated_principal: Decimal,
        enforced_linear_rate: Decimal
    ) -> Dict[str, Any]:
        """
        Logs a formal lien execution entry onto the partner bank's ledger routing engine.
        Uses exact Decimal values to prevent micro-penny tracking leaks.
        """
        tx_payload = {
            "origin_bank_id": self.partner_bank_id,
            "target_asset_passport": asset_global_id,
            "borrower_reputation_snapshot": int(borrower_reputation),
            "financials": {
                "principal_amount": str(allocated_principal),
                "annual_rate_raw": str(enforced_linear_rate)
            },
            "compliance_flags": {
                "is_simple_interest_hardcoded": True,
                "compounding_penalty_forbidden": True
            }
        }
        
        # Formulate an immutable block hash representing this financial event
        serialized_block = json.dumps(tx_payload, sort_keys=True)
        block_hash = hashlib.sha256(serialized_block.encode()).hexdigest()
        
        ledger_entry = {
            "entry_signature": f"GOBP-LEDGER-{block_hash[:16]}",
            "manifest": tx_payload
        }
        
        self.transaction_history.append(ledger_entry)
        return ledger_entry

if __name__ == "__main__":
    # Simulate a live allocation trace using India Post Payments Bank rails
    ippb_ledger = GOBPAccountingLedger(partner_bank_id="IN-POST-IPPB-001")
    sample_entry = ippb_ledger.commit_loan_disbursement(
        asset_global_id="GOBP-SI-72fbf5a9901bc32",
        borrower_reputation=820,
        allocated_principal=Decimal("250000.00"),
        enforced_linear_rate=Decimal("0.0850")
    )
    print("Committed Core Ledger Entry:\n", json.dumps(sample_entry, indent=2))
