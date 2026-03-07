"""
Test VeriCheck with the new safe job dataset
Verifies that all trusted domains are properly whitelisted
"""

import requests
import json

BASE_URL = "http://localhost:5000/api"

# Safe job dataset from user
safe_jobs_dataset = [
    {
        "job_text": "Software Engineer position at Infosys. Apply through official career portal.",
        "url": "https://www.infosys.com/careers",
        "expected": "SAFE"
    },
    {
        "job_text": "Junior Web Developer role posted on LinkedIn Jobs.",
        "url": "https://www.linkedin.com/jobs",
        "expected": "SAFE"
    },
    {
        "job_text": "Campus placement notification from TCS.",
        "url": "https://www.tcs.com/careers",
        "expected": "SAFE"
    },
    {
        "job_text": "Internship opportunity listed on Internshala.",
        "url": "https://internshala.com",
        "expected": "SAFE"
    },
    {
        "job_text": "Government job notification published on official website.",
        "url": "https://www.india.gov.in",
        "expected": "SAFE"
    },
    {
        "job_text": "Walk-in interview announcement on company career page.",
        "url": "https://careers.microsoft.com",
        "expected": "SAFE"
    },
    {
        "job_text": "Job opening posted by Amazon Careers.",
        "url": "https://www.amazon.jobs",
        "expected": "SAFE"
    },
    {
        "job_text": "Recruitment drive announced on company website.",
        "url": "https://careers.google.com",
        "expected": "SAFE"
    },
    {
        "job_text": "Official job posting shared by HR via company email.",
        "url": "https://www.ibm.com/employment",
        "expected": "SAFE"
    },
    {
        "job_text": "Verified job listing on Naukri.com.",
        "url": "https://www.naukri.com",
        "expected": "SAFE"
    }
]

print("\n" + "="*80)
print("🔍 VeriCheck Safe Jobs Dataset Verification")
print("="*80)
print(f"Testing {len(safe_jobs_dataset)} legitimate job postings from trusted sources")
print("="*80 + "\n")

passed = 0
failed = 0

for idx, job in enumerate(safe_jobs_dataset, 1):
    print(f"\n{'='*80}")
    print(f"TEST {idx}/10: {job['url']}")
    print(f"{'='*80}")
    
    # Test URL analysis
    payload = {
        "type": "url",
        "data": job["url"],
        "email": "test@vericheck.com"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/analyze", json=payload)
        response.raise_for_status()
        result = response.json()
        
        print(f"📝 Job: {job['job_text'][:60]}...")
        print(f"🔗 URL: {job['url']}")
        print(f"\n📊 RESULT:")
        print(f"   Verdict: {result['verdict']}")
        print(f"   Score: {result['score']}")
        print(f"   Risk Level: {result['risk_level']}")
        print(f"   Source Type: {result.get('source_type', 'N/A')}")
        
        # Check if it's marked as Safe
        is_safe = result['verdict'] == "Safe" and result['score'] >= 95
        
        if is_safe:
            print(f"\n✅ PASSED - Correctly identified as Safe")
            passed += 1
        else:
            print(f"\n❌ FAILED - Expected Safe, got {result['verdict']} (Score: {result['score']})")
            failed += 1
            
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        failed += 1

# Summary
print(f"\n{'='*80}")
print(f"📊 SUMMARY")
print(f"{'='*80}")
print(f"✅ Passed: {passed}/{len(safe_jobs_dataset)}")
print(f"❌ Failed: {failed}/{len(safe_jobs_dataset)}")
print(f"📈 Success Rate: {(passed/len(safe_jobs_dataset))*100:.1f}%")
print(f"{'='*80}\n")

if passed == len(safe_jobs_dataset):
    print("🎉 ALL TESTS PASSED! All trusted domains are properly whitelisted.\n")
else:
    print("⚠️ Some tests failed. Review the trusted_domains list.\n")
