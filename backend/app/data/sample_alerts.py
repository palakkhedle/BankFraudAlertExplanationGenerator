SAMPLE_ALERTS = [
    {
        "id": "FRD-2024-001",
        "name": "Unusual Location Transaction",
        "severity": "high",
        "alert": {
            "alertId": "FRD-2024-001234",
            "timestamp": "2024-03-27T18:30:00Z",
            "accountId": "****5678",
            "cardLast4": "4532",
            "transactionAmount": 2500.00,
            "currency": "USD",
            "merchant": "Electronics Mega Store",
            "merchantCategory": "Electronics",
            "transactionLocation": {
                "city": "Mumbai",
                "country": "India",
                "coordinates": {"lat": 19.0760, "lng": 72.8777}
            },
            "userLocation": {
                "city": "Delhi",
                "country": "India",
                "coordinates": {"lat": 28.7041, "lng": 77.1025}
            },
            "fraudIndicators": [
                {
                    "type": "unusual_location",
                    "description": "Transaction location 1,400km from registered address",
                    "riskScore": 75
                },
                {
                    "type": "high_value",
                    "description": "Amount 3.2x higher than average transaction",
                    "riskScore": 60
                }
            ],
            "deviceFingerprint": {
                "deviceType": "mobile",
                "os": "Android",
                "browser": "Chrome",
                "isNewDevice": True
            },
            "riskScore": 82,
            "status": "pending_review"
        }
    },
    {
        "id": "FRD-2024-002",
        "name": "Multiple Failed Attempts",
        "severity": "critical",
        "alert": {
            "alertId": "FRD-2024-002456",
            "timestamp": "2024-03-27T22:15:00Z",
            "accountId": "****9012",
            "cardLast4": "7890",
            "fraudIndicators": [
                {
                    "type": "velocity_check",
                    "description": "7 failed login attempts in 10 minutes",
                    "riskScore": 90
                },
                {
                    "type": "credential_stuffing",
                    "description": "Multiple username/password combinations tried",
                    "riskScore": 85
                },
                {
                    "type": "suspicious_ip",
                    "description": "IP address associated with known proxy service",
                    "riskScore": 70
                }
            ],
            "deviceFingerprint": {
                "deviceType": "desktop",
                "os": "Windows",
                "browser": "Firefox",
                "isNewDevice": True,
                "vpnDetected": True
            },
            "riskScore": 95,
            "status": "blocked",
            "actionTaken": "Account temporarily locked"
        }
    },
    {
        "id": "FRD-2024-003",
        "name": "Card Not Present Fraud",
        "severity": "medium",
        "alert": {
            "alertId": "FRD-2024-003789",
            "timestamp": "2024-03-27T14:45:00Z",
            "accountId": "****3456",
            "cardLast4": "2109",
            "transactionAmount": 899.99,
            "currency": "USD",
            "merchant": "Online Gaming Store",
            "merchantCategory": "Digital Goods",
            "fraudIndicators": [
                {
                    "type": "cnp_fraud",
                    "description": "Card-not-present transaction from new merchant",
                    "riskScore": 55
                },
                {
                    "type": "unusual_category",
                    "description": "First transaction in gaming category",
                    "riskScore": 45
                }
            ],
            "riskScore": 65,
            "status": "pending_review"
        }
    },
    {
        "id": "FRD-2024-004",
        "name": "Account Takeover Pattern",
        "severity": "critical",
        "alert": {
            "alertId": "FRD-2024-004123",
            "timestamp": "2024-03-27T09:20:00Z",
            "accountId": "****7890",
            "fraudIndicators": [
                {
                    "type": "account_takeover",
                    "description": "Contact information changed followed by large withdrawal",
                    "riskScore": 88
                },
                {
                    "type": "unusual_behavior",
                    "description": "First wire transfer in account history",
                    "riskScore": 75
                }
            ],
            "riskScore": 92,
            "status": "blocked",
            "actionTaken": "Account frozen, customer contact required"
        }
    },
    {
        "id": "FRD-2024-005",
        "name": "Suspicious Merchant Activity",
        "severity": "medium",
        "alert": {
            "alertId": "FRD-2024-005567",
            "timestamp": "2024-03-27T16:00:00Z",
            "accountId": "****4321",
            "cardLast4": "8765",
            "transactionAmount": 1.00,
            "currency": "USD",
            "merchant": "Test Merchant LLC",
            "merchantCategory": "Miscellaneous",
            "fraudIndicators": [
                {
                    "type": "card_testing",
                    "description": "Small transaction typical of card validation",
                    "riskScore": 70
                },
                {
                    "type": "suspicious_merchant",
                    "description": "Merchant flagged in fraud database",
                    "riskScore": 65
                }
            ],
            "riskScore": 68,
            "status": "pending_review"
        }
    }
]
