"""
Quick verification test for the new 4-tier scoring system
Tests each tier to confirm correct classification
"""

import requests
import json

BASE_URL = "http://localhost:5000/api"

# Test cases for each tier
verification_tests = [
    {
        "name": "Tier 1: Safe (95-100)",
        "type": "url",
        "data": "https://www.linkedin.com/jobs/view/software-engineer",
        "expected_verdict": "Safe",
        "expected_score_min": 95
    },
    {
        "name": "Tier 2: Moderate Safe (75-94)",
        "type": "job",
        "data": "Software Engineer position. Apply at careers@company.com",
        "expected_verdict": "Moderate Safe",
        "expected_score_range": (75, 94)
    },
    {
        "name": "Tier 3: Moderate Unsafe (50-74)",
        "type": "url",
        "data": "https://google-careers-job.online",
        "expected_verdict": "Moderate Unsafe",
        "expected_score_range": (50, 74)
    },
    {
        "name": "Tier 4: Unsafe (0-49)",
        "type": "job",
        "data": "Data Entry Executive. Earn ₹5000/day. Pay ₹999 registration fee.",
        "expected_verdict": "Unsafe",
        "expected_score_max": 49
    }
]

print("\n" + "="*80)
print("🔍 VeriCheck New Scoring System Verification")
print("="*80)
print("\nNew 4-Tier System:")
print("  95-100: Safe (LOW RISK)")
print("  75-94:  Moderate Safe (MODERATE-LOW RISK)")
print("  50-74:  Moderate Unsafe (MODERATE-HIGH RISK)")
print("  0-49:   Unsafe (CRITICAL RISK)")
print("="*80 + "\n")

for idx, test in enumerate(verification_tests, 1):
    print(f"\n{'='*80}")
    print(f"TEST {idx}: {test['name']}")
    print(f"{'='*80}")
    
    payload = {
        "type": test["type"],
        "data": test["data"],
        "email": "test@vericheck.com"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/analyze", json=payload)
        response.raise_for_status()
        result = response.json()
        
        print(f"\n📥 INPUT: {test['data'][:80]}...")
        print(f"\n📊 RESULT:")
        print(f"   Verdict: {result['verdict']}")
        print(f"   Score: {result['score']}")
        print(f"   Risk Level: {result['risk_level']}")
        
        # Validation
        verdict_match = result['verdict'] == test['expected_verdict']
        
        score_match = False
        if 'expected_score_min' in test:
            score_match = result['score'] >= test['expected_score_min']
        elif 'expected_score_max' in test:
            score_match = result['score'] <= test['expected_score_max']
        elif 'expected_score_range' in test:
            min_score, max_score = test['expected_score_range']
            score_match = min_score <= result['score'] <= max_score
        
        if verdict_match and score_match:
            print(f"\n✅ PASSED - Correct tier classification!")
        else:
            print(f"\n❌ FAILED")
            if not verdict_match:
                print(f"   Expected verdict: {test['expected_verdict']}, got: {result['verdict']}")
            if not score_match:
                print(f"   Score out of expected range")
        
    except Exception as e:
        print(f"\n❌ ERROR: {e}")

print(f"\n{'='*80}")
print("✅ Verification Complete!")
print("="*80 + "\n")
