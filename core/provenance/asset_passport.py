import hashlib
import json
from typing import Dict, Any, List

def generate_asset_passport(
    molecular_signature: str,
    owner_id_hash: str,
    invoice_number: str,
    tax_paid_amount: float,
    metal_type: str,
    weight_grams: float,
    purity_percentage: float
) -> Dict[str, Any]:
    """
    Creates an immutable, cryptographically secure digital passport 
    for physical metal assets to establish clean provenance.
    """
    metadata = {
        "asset_attributes": {
            "metal": metal_type.upper(),
            "weight_g": weight_grams,
            "purity_pct": purity_percentage
        },
        "lineage": {
            "owner_hash": owner_id_hash,
            "purchase_invoice": invoice_number,
            "tax_compliance_verified": tax_paid_amount > 0
        },
        "hardware_anchors": {
            "molecular_signature_hash": hashlib.sha256(molecular_signature.encode()).hexdigest()
        }
    }
    
    # Generate unified asset ID signature
    passport_string = json.dumps(metadata, sort_keys=True)
    asset_uuid = hashlib.sha256(passport_string.encode()).hexdigest()
    
    return {
        "asset_global_id": f"GOBP-{metal_type.upper()[:2]}-{asset_uuid[:16]}",
        "passport_manifest": metadata
    }

if __name__ == "__main__":
    # Test building a digital asset passport for 600g of verified Gold
    sample_passport = generate_asset_passport(
        molecular_signature="XRF-999-GOLD-SIG-772183",
        owner_id_hash="UIDAI-HASH-8821X",
        invoice_number="GST-IN-2026-9901",
        tax_paid_amount=18000.0,
        metal_type="GOLD",
        weight_grams=600.0,
        purity_percentage=99.9
    )
    print("Generated Asset Passport:\n", json.dumps(sample_passport, indent=2))
