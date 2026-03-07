"""
VeriCheck Live Test Suite
Tests the detection system against real training data
"""

import requests
import json
from datetime import datetime

# API Configuration
BASE_URL = "http://localhost:5000/api"
TEST_EMAIL = "test@vericheck.com"

# Test Cases from Training Dataset
test_cases = [
    {
        "id": "TEST 1",
        "name": "Work From Home Scam - Data Entry",
        "type": "job",
        "data": """Online Data Entry Executive
Earn ₹3,000/day. No experience. Pay ₹999 to start.
Apply now: http://data-entry-job-now.online""",
        "expected": {
            "verdict": "Unsafe",
            "score_range": (0, 25),
            "risk_level": "CRITICAL",
            "categories": ["Work From Home Scam", "Payment Scam"],
            "should_detect": [
                "data entry executive",
                "earn ₹",
                "no experience",
                "pay ₹999"
            ],
            "warnings_should_contain": [
                "FAKE JOB ALERT",
                "PAYMENT SCAM ALERT",
                "DO NOT PAY"
            ]
        }
    },
    {
        "id": "TEST 2",
        "name": "Fake MNC Impersonation",
        "type": "job",
        "data": """Cloud Support Engineer
Selected without interview! HR interview only on WhatsApp.
Pay offer letter fee ₹1,999 for urgent joining.
Confirm here: http://careers-mnc-global.com""",
        "expected": {
            "verdict": "Unsafe",
            "score_range": (0, 25),
            "risk_level": "CRITICAL",
            "categories": ["Fake MNC Impersonation", "Payment Scam"],
            "should_detect": [
                "cloud support engineer",
                "selected without interview",
                "hr interview on whatsapp",
                "offer letter fee"
            ],
            "warnings_should_contain": [
                "FAKE JOB ALERT",
                "MNC SCAM",
                "PAYMENT SCAM"
            ]
        }
    },
    {
        "id": "TEST 3",
        "name": "Internship / Student Scam",
        "type": "job",
        "data": """Paid Summer Intern - Data Science
Internship + Certificate guaranteed!
Security fee ₹1,499. Limited seats - Register today.
Join: http://internship-offer.education""",
        "expected": {
            "verdict": "Unsafe",
            "score_range": (0, 25),
            "risk_level": "CRITICAL",
            "categories": ["Internship Scam", "Payment Scam"],
            "should_detect": [
                "summer intern",
                "security fee",
                "limited seats"
            ],
            "warnings_should_contain": [
                "FAKE JOB ALERT",
                "STUDENT SCAM",
                "PAYMENT SCAM"
            ]
        }
    },
    {
        "id": "TEST 4",
        "name": "Crypto / Investment Scam",
        "type": "job",
        "data": """Crypto Trading Assistant
Earn by following our trading signals! 
Deposit mandatory for company wallet access.
Start earning: http://crypto-job-profit.xyz""",
        "expected": {
            "verdict": "Unsafe",
            "score_range": (0, 25),
            "risk_level": "CRITICAL",
            "categories": ["Crypto/Investment Scam", "Payment Scam"],
            "should_detect": [
                "crypto trading assistant",
                "crypto",
                "trading signals",
                "deposit mandatory"
            ],
            "warnings_should_contain": [
                "FAKE JOB ALERT",
                "INVESTMENT FRAUD"
            ]
        }
    },
    {
        "id": "TEST 5",
        "name": "Task-Based / Delivery Scam",
        "type": "job",
        "data": """App Rating Agent
Rate apps & get paid instantly!
Complete 10 tasks/day. Earn per task.
Withdraw anytime: http://app-review-job.live""",
        "expected": {
            "verdict": "Moderate Risk",  # Could be Unsafe depending on scoring
            "score_range": (20, 50),
            "risk_level": ["MODERATE-HIGH", "CRITICAL"],
            "categories": ["Task-Based Scam"],
            "should_detect": [
                "app rating agent",
                "rate apps",
                "earn per task"
            ]
        }
    },
    {
        "id": "TEST 6",
        "name": "Moderate Risk - Suspicious URL with HTTPS",
        "type": "url",
        "data": "https://google-careers-job.online",
        "expected": {
            "verdict": "Moderate Risk",
            "score_range": (26, 50),
            "risk_level": "MODERATE-HIGH",
            "should_detect": [
                "dangerous_tld.online"
            ],
            "source_type": "Potentially Dangerous"
        }
    },
    {
        "id": "TEST 7",
        "name": "Safe - Legitimate URL",
        "type": "url",
        "data": "https://www.linkedin.com/jobs/view/data-analyst-5432",
        "expected": {
            "verdict": "Safe",
            "score_range": (76, 100),
            "risk_level": "LOW",
            "source_type": "Verified Trusted",
            "warnings_count": 0
        }
    },
    {
        "id": "TEST 8",
        "name": "Safe - Legitimate Job Posting",
        "type": "job",
        "data": """Software Engineer - Full Stack
Requirements: 5+ years experience in React, Node.js, Python
Location: Bangalore, India
Competitive salary and benefits package
Apply at: careers@techcompany.com
Interview process: Technical + HR rounds""",
        "expected": {
            "verdict": "Safe",
            "score_range": (76, 100),
            "risk_level": "LOW",
            "flags_count": 0
        }
    }
]


def run_test(test_case):
    """Run a single test case and return results"""
    print(f"\n{'='*80}")
    print(f"🧪 {test_case['id']}: {test_case['name']}")
    print(f"{'='*80}")
    
    # Prepare request
    payload = {
        "type": test_case["type"],
        "data": test_case["data"],
        "email": TEST_EMAIL
    }
    
    print(f"\n📤 INPUT ({test_case['type'].upper()}):")
    print(f"{test_case['data'][:200]}...")
    
    try:
        # Make API request
        response = requests.post(f"{BASE_URL}/analyze", json=payload)
        response.raise_for_status()
        result = response.json()
        
        # Display results
        print(f"\n📊 ACTUAL RESULTS:")
        print(f"   Verdict: {result['verdict']}")
        print(f"   Score: {result['score']}")
        print(f"   Risk Level: {result['risk_level']}")
        print(f"   Source Type: {result.get('source_type', 'N/A')}")
        print(f"   Flags Detected ({len(result.get('flags', []))}): {', '.join(result.get('flags', [])[:10])}")
        
        if result.get('warnings'):
            print(f"\n⚠️  WARNINGS ({len(result['warnings'])}):")
            for warning in result['warnings']:
                print(f"   - {warning}")
        
        # Validate against expected results
        print(f"\n✅ EXPECTED:")
        expected = test_case['expected']
        print(f"   Verdict: {expected['verdict']}")
        print(f"   Score Range: {expected['score_range']}")
        print(f"   Risk Level: {expected.get('risk_level', 'N/A')}")
        
        # Validation
        validation_results = {
            "test_id": test_case['id'],
            "test_name": test_case['name'],
            "passed": True,
            "details": []
        }
        
        # Check verdict
        if result['verdict'] != expected['verdict']:
            # Allow some flexibility for borderline cases
            if not (expected['verdict'] == "Moderate Risk" and result['verdict'] == "Unsafe"):
                validation_results['passed'] = False
                validation_results['details'].append(
                    f"❌ Verdict mismatch: got '{result['verdict']}', expected '{expected['verdict']}'"
                )
        
        # Check score range
        score = result['score']
        expected_min, expected_max = expected['score_range']
        if not (expected_min <= score <= expected_max):
            # Allow 10 point margin for borderline cases
            if not (expected_min - 10 <= score <= expected_max + 10):
                validation_results['passed'] = False
                validation_results['details'].append(
                    f"⚠️  Score out of range: {score} (expected {expected_min}-{expected_max})"
                )
        
        # Check if expected flags are detected
        if 'should_detect' in expected:
            flags_lower = [f.lower() for f in result.get('flags', [])]
            for expected_flag in expected['should_detect']:
                flag_found = any(expected_flag.lower() in flag for flag in flags_lower)
                if not flag_found:
                    validation_results['details'].append(
                        f"⚠️  Expected flag not detected: '{expected_flag}'"
                    )
        
        # Check if expected warnings are present
        if 'warnings_should_contain' in expected:
            warnings_text = ' '.join(result.get('warnings', [])).lower()
            for expected_text in expected['warnings_should_contain']:
                if expected_text.lower() not in warnings_text:
                    validation_results['details'].append(
                        f"⚠️  Expected warning not found: '{expected_text}'"
                    )
        
        # Print validation summary
        print(f"\n{'✅ VALIDATION PASSED' if validation_results['passed'] else '❌ VALIDATION ISSUES'}")
        if validation_results['details']:
            for detail in validation_results['details']:
                print(f"   {detail}")
        
        return {
            **validation_results,
            "actual_result": result
        }
        
    except requests.exceptions.RequestException as e:
        print(f"\n❌ ERROR: API request failed - {e}")
        return {
            "test_id": test_case['id'],
            "test_name": test_case['name'],
            "passed": False,
            "details": [f"API Error: {str(e)}"],
            "actual_result": None
        }


def main():
    """Run all tests and generate report"""
    print("\n" + "="*80)
    print("🧪 VeriCheck Live Test Suite - Training Dataset Validation")
    print("="*80)
    print(f"Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Total Tests: {len(test_cases)}")
    print(f"API Endpoint: {BASE_URL}")
    
    # Check if server is running
    try:
        response = requests.get(f"{BASE_URL.replace('/api', '')}/")
        print("✅ Server is running")
    except:
        print("❌ Server is not running. Please start the Flask server first.")
        print("   Run: python server/app.py")
        return
    
    # Run all tests
    results = []
    for test_case in test_cases:
        result = run_test(test_case)
        results.append(result)
    
    # Generate summary
    print("\n" + "="*80)
    print("📊 TEST SUMMARY")
    print("="*80)
    
    passed_count = sum(1 for r in results if r['passed'])
    total_count = len(results)
    
    print(f"\n✅ Passed: {passed_count}/{total_count}")
    print(f"❌ Failed: {total_count - passed_count}/{total_count}")
    print(f"📈 Success Rate: {(passed_count/total_count)*100:.1f}%")
    
    # Category breakdown
    print(f"\n📋 TEST RESULTS BY CATEGORY:")
    for result in results:
        status = "✅ PASS" if result['passed'] else "❌ FAIL"
        print(f"   {status} - {result['test_id']}: {result['test_name']}")
        if not result['passed'] and result['details']:
            for detail in result['details']:
                print(f"        {detail}")
    
    print(f"\n{'='*80}")
    print(f"Completed: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*80}\n")
    
    # Save results to file
    output_file = "test_results.json"
    with open(output_file, 'w') as f:
        json.dump({
            "timestamp": datetime.now().isoformat(),
            "total_tests": total_count,
            "passed": passed_count,
            "failed": total_count - passed_count,
            "success_rate": (passed_count/total_count)*100,
            "results": results
        }, f, indent=2)
    
    print(f"📄 Detailed results saved to: {output_file}\n")


if __name__ == "__main__":
    main()
