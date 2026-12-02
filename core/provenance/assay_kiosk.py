import hashlib
import json
import time
from typing import Dict, Any, List

def format_kiosk_assay_payload(
    kiosk_id: str,
    operator_signature: str,
    xrf_elements: Dict[str, float],
    ultrasonic_velocity_mps: float,
    measured_weight_grams: float,
    declared_purity_pct: float
) -> Dict[str, Any]:
    """
    Formats and signs structural hardware telemetry from an edge validation kiosk.
    Integrates X-ray Fluorescence (XRF) and Ultrasonic velocity tracking.
    """
    timestamp = int(time.time())
    
    # Establish structural payload data block
    telemetry_data = {
        "hardware_metadata": {
            "kiosk_uuid": kiosk_id,
            "ingestion_timestamp": timestamp,
            "operator_id_hash": hashlib.sha256(operator_signature.encode()).hexdigest()
        },
        "spectrometry_metrics": {
            "xrf_composition_percentage": xrf_elements,
            "ultrasonic_velocity_meters_per_sec": ultrasonic_velocity_mps,
            "scale_weight_grams": round(measured_weight_grams, 4)
        },
        "compliance_assessment": {
            "calculated_variance_pct": round(abs(xrf_elements.get("Ag", 0.0) if "Ag" in xrf_elements else xrf_elements.get("Au", 0.0) - declared_purity_pct), 2),
            "is_adulteration_anomaly_detected": ultrasonic_velocity_mps < 2000 or ultrasonic_velocity_mps > 3500
        }
    }
    
    # Generate cryptographic payload signature for internal verification
    serialized_payload = json.dumps(telemetry_data, sort_keys=True)
    payload_hash = hashlib.sha256(serialized_payload.encode()).hexdigest()
    
    return {
        "payload_signature": f"GOBP-SIG-{payload_hash[:16]}",
        "telemetry_packet": telemetry_data
    }

if __name__ == "__main__":
    # Test building an edge kiosk assay telemetry packet for a silver bar
    mock_xrf_data = {"Ag": 92.51, "Cu": 7.42, "Pb": 0.05, "Fe": 0.02}
    sample_packet = format_kiosk_assay_payload(
        kiosk_id="KIOSK-IND-POST-DL01",
        operator_signature="OP-EMP-7721",
        xrf_elements=mock_xrf_data,
        ultrasonic_velocity_mps=2740.0,
        measured_weight_grams=1024.55,
        declared_purity_pct=92.50
    )
    print("Generated Kiosk Telemetry Packet:\n", json.dumps(sample_packet, indent=2))
