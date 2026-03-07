from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
from textblob import TextBlob
from werkzeug.security import generate_password_hash, check_password_hash
import datetime
import os

app = Flask(__name__)
CORS(app)

DB_PATH = os.path.join(os.path.dirname(__file__), 'vericheck.db')

def get_db_connection():
    try:
        conn = sqlite3.connect(DB_PATH, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        return conn
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
        return None

def init_db():
    conn = get_db_connection()
    if conn:
        try:
            cursor = conn.cursor()
            
           
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS Users (
                    UserID INTEGER PRIMARY KEY AUTOINCREMENT,
                    FullName TEXT NOT NULL,
                    Email TEXT UNIQUE NOT NULL,
                    PasswordHash TEXT NOT NULL,
                    CreatedAt TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
          
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS Scans (
                    ScanID INTEGER PRIMARY KEY AUTOINCREMENT,
                    UserID INTEGER NOT NULL,
                    ContentType TEXT NOT NULL,
                    ContentSnippet TEXT,
                    Verdict TEXT NOT NULL,
                    TrustScore INTEGER NOT NULL,
                    Details TEXT,
                    ScanDate TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (UserID) REFERENCES Users(UserID)
                )
            ''')
            
            conn.commit()
            conn.close()
            print("✅ Database initialized successfully")
        except Exception as e:
            print(f"❌ Database initialization failed: {e}")
    else:
        print("❌ Could not connect to database for initialization")


@app.route('/api/register', methods=['POST'])
def register():
    data = request.json
    name = data.get('name')
    email = data.get('email')
    password = data.get('password')

    if not name or not email or not password:
        return jsonify({"error": "Missing fields"}), 400

    hashed_pw = generate_password_hash(password) 

    conn = get_db_connection()
    if conn:
        try:
            cursor = conn.cursor()
        
            cursor.execute("SELECT UserID FROM Users WHERE Email = ?", (email,))
            if cursor.fetchone():
                return jsonify({"error": "Email already registered"}), 409

            cursor.execute("INSERT INTO Users (FullName, Email, PasswordHash) VALUES (?, ?, ?)", 
                           (name, email, hashed_pw))
            conn.commit()
            conn.close()
            return jsonify({"message": "User created! Please log in."}), 201
        except Exception as e:
            return jsonify({"error": str(e)}), 500
    return jsonify({"error": "DB Connection Failed"}), 500

@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    email = data.get('email')
    password = data.get('password')

    conn = get_db_connection()
    if conn:
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT FullName, PasswordHash FROM Users WHERE Email = ?", (email,))
            user = cursor.fetchone()
            conn.close()

            if user and check_password_hash(user['PasswordHash'], password):
                
                return jsonify({"message": "Success", "name": user['FullName'], "email": email}), 200
            else:
                return jsonify({"error": "Invalid credentials"}), 401
        except Exception as e:
            return jsonify({"error": str(e)}), 500
    return jsonify({"error": "DB Connection Failed"}), 500


@app.route('/api/analyze', methods=['POST'])
def analyze_content():
    data = request.json
    content_type = data.get('type') 
    content_data = data.get('data')
    user_email = data.get('email')

   
    base_score = 100
    breakdown = {"language": 100, "source": 50, "risk": 0} 
    flags = []
    warnings = []
    source_type = "Unknown"
    explanation = "Analysis complete."

  
    
   
    fake_job_titles = [
        'data entry executive', 'typing specialist', 'form filling agent', 
        'whatsapp chat operator', 'online typing',
        'cloud support engineer', 'software tester', 'digital marketing executive',
        'summer intern', 'brand ambassador', 'data science intern', 'campus ambassador',
        'crypto trading assistant', 'nft promotion', 'investment advisor', 
        'trading assistant', 'crypto analyst',
        'package review', 'app rating agent', 'task completion officer',
        'review executive', 'rating agent'
    ]
    
    scam_domain_keywords = [
        'data-entry', 'typing-work', 'formfill', 'chat-job', 'careers-mnc',
        'it-career', 'marketing-hire', 'internship-offer', 'student-career',
        'learn-and-earn', 'crypto-job', 'nft-earn', 'invest-career',
        'easy-money', 'app-review', 'task-income', 'fast-money', 'quick-cash',
        'earn-now', 'job-apply', 'career-confirm', 'hire-now', 'offer-letter'
    ]
    
    dangerous_tlds = ['.online', '.site', '.xyz', '.top', '.live', '.tech', 
                      '.click', '.work', '.bid', '.win', '.trade', '.education']
    
    work_from_home_scams = [
        'earn ₹', 'earn rs', 'earn daily', 'simple typing', 'data entry',
        'form filling', 'instant joining', 'no experience needed',
        'salary ₹', 'per day earning'
    ]
    
    fake_mnc_patterns = [
        'selected without interview', 'offer letter fee', 'hr interview on whatsapp',
        'urgent joining', 'global clients', 'onboarding charge', 'document fee',
        'confirmed selection', 'immediate joining'
    ]
    
    internship_scams = [
        'security fee', 'internship fee', 'certificate fee', 'register today',
        'limited seats', 'free training', 'job guarantee', 'training fee',
        'stipend ₹', 'paid internship'
    ]
    
    crypto_investment_scams = [
        'crypto', 'nft', 'trading signals', 'deposit mandatory', 'wallet access',
        'bitcoin', 'blockchain', 'investment opportunity', 'daily profit',
        'guaranteed returns', 'crypto earnings'
    ]
    
    task_based_scams = [
        'review parcels', 'rate apps', 'complete tasks', 'earn per task',
        'withdraw anytime', 'instant payment', 'app rating', 'package review',
        'task completion', 'daily tasks'
    ]
    
    suspicious_keywords = [
        'easy money', 'no experience', 'urgent', 'click here', 'whatsapp', 
        'lottery', 'investment', 'profit', 'bank account', 'password', 
        'verify', 'suspended', 'act now', 'limited time', 'guaranteed income'
    ]
    
    trusted_domains = [
        'bbc.com', 'reuters.com', 'nytimes.com', 'techcrunch.com',
        'linkedin.com', 'google.com', 'microsoft.com', 'amazon.jobs', 
        'apple.com/careers', 'careers.google.com', 'careers.microsoft.com',
        'ibm.com', 'ibm.com/employment',
        'infosys.com', 'infosys.com/careers', 'tcs.com', 'tcs.com/careers',
        'wipro.com', 'wipro.com/careers', 'hcl.com', 'hcl.com/careers',
        'techmahindra.com', 'ltimindtree.com',
        'indeed.com', 'glassdoor.com', 'naukri.com', 'monster.com',
        'internshala.com', 'shine.com', 'foundit.in', 'instahyre.com',
        'gov.in', 'india.gov.in', 'ssc.nic.in', 'upsc.gov.in'
    ]
    
    malicious_domains = [
        'bit.ly', 'tinyurl.com', 'clickhere', 'free-', 'promo-',
        'win-', 'prize-', 'cash-', 'earn-fast', 'quick-money'
    ]
    
    job_fraud_keywords = [
        'work from home', 'no interview', 'upfront payment', 'registration fee',
        'pay to apply', 'advance fee', 'processing fee', 'training fee',
        'telegram group', 'whatsapp group', 'google pay', 'paytm',
        'immediate joining', 'no skills required', 'earn daily'
    ]
    
    payment_scams = [
        'send money', 'transfer fee', 'deposit required', 'pay first',
        'western union', 'moneygram', 'bitcoin', 'cryptocurrency wallet',
        'pay ₹', 'pay rs', 'fee ₹', 'security deposit', 'registration charge'
    ]

    if content_type == 'url':
        url_lower = content_data.lower()
        scam_score = 0
        scam_reasons = []
        
        if any(domain in url_lower for domain in trusted_domains):
            breakdown['source'] = 100
            source_type = "Verified Trusted"
            explanation = "✅ This URL belongs to a verified trusted organization."
            base_score = 100
            
        else:
            tld_found = [tld for tld in dangerous_tlds if url_lower.endswith(tld) or tld + '/' in url_lower]
            if tld_found:
                scam_score += 40
                scam_reasons.append(f"Suspicious domain extension ({tld_found[0]})")
                flags.append(f"dangerous_tld{tld_found[0]}")
            
            scam_keywords_found = [kw for kw in scam_domain_keywords if kw in url_lower]
            if scam_keywords_found:
                scam_score += 30
                scam_reasons.append(f"Scam pattern in URL ({', '.join(scam_keywords_found[:2])})")
                flags.extend([f"scam_keyword_{kw}" for kw in scam_keywords_found[:3]])
            
            malicious_found = [pattern for pattern in malicious_domains if pattern in url_lower]
            if malicious_found:
                scam_score += 35
                scam_reasons.append(f"Known malicious pattern ({malicious_found[0]})")
                flags.append("known_malicious")
            
            is_http = url_lower.startswith("http://")
            is_https = url_lower.startswith("https://")
            
            if is_http:
                scam_score += 25
                scam_reasons.append("Insecure HTTP connection")
                flags.append("no_encryption")
            
            phishing_keywords = ['login', 'verify', 'account', 'secure', 'update', 'confirm', 'validation']
            phishing_found = [kw for kw in phishing_keywords if kw in url_lower]
            if phishing_found and not any(domain in url_lower for domain in trusted_domains):
                scam_score += 20
                scam_reasons.append("Phishing-related keywords in URL")
                flags.extend(phishing_found)
            
            final_scam_score = min(100, scam_score)
            
            if final_scam_score >= 70:
                breakdown['source'] = 10
                source_type = "🚫 Known Scam Pattern"
                base_score = 15
                explanation = f"⛔ SCAM DETECTED: {', '.join(scam_reasons)}. This URL matches known fraudulent job scam patterns."
                warnings.append("🚨 CRITICAL: This URL is likely a SCAM - DO NOT CLICK, DO NOT PAY ANY FEES")
                warnings.append("Report this to cybercrime.gov.in immediately")
                
            elif final_scam_score >= 50:
                breakdown['source'] = 20
                source_type = "⚠️ High Risk Domain"
                base_score = 25
                explanation = f"⚠️ Multiple suspicious indicators: {', '.join(scam_reasons)}. Likely a scam website."
                warnings.append("DANGER: High probability of fraud - avoid interaction")
                warnings.append("Never share personal information or make payments")
                
            elif final_scam_score >= 30:
                breakdown['source'] = 35
                source_type = "Potentially Dangerous"
                base_score = 40
                explanation = f"⚠️ Suspicious indicators detected: {', '.join(scam_reasons)}."
                warnings.append("Exercise extreme caution - verify legitimacy independently")
                
            elif is_http:
                breakdown['source'] = 20
                source_type = "Insecure Connection"
                base_score = 30
                explanation = "⚠️ This site uses HTTP (not HTTPS). Your data is NOT encrypted and can be intercepted."
                flags.append("no_encryption")
                warnings.append("Unencrypted connection - avoid entering sensitive information")
                
            elif is_https and scam_score == 0:
                breakdown['source'] = 60
                source_type = "Unverified Domain"
                base_score = 65
                explanation = "ℹ️ HTTPS enabled but domain is not in our trusted database. Exercise caution."
                warnings.append("Unknown domain - verify legitimacy before proceeding")
            
            else:
                breakdown['source'] = 50
                source_type = "Unknown Domain"
                base_score = 55
                explanation = "ℹ️ Unable to fully verify this URL. Proceed with caution."
                warnings.append("Limited information - verify source authenticity")

    elif content_type in ['text', 'job']:
        content_lower = content_data.lower()
        detected_categories = []
        category_scores = {}
        
        fake_title_found = [title for title in fake_job_titles if title in content_lower]
        if fake_title_found:
            base_score -= 40
            flags.extend(fake_title_found[:3])
            warnings.append(f"🚨 FAKE JOB ALERT: '{fake_title_found[0]}' matches known scam job titles")
        

        wfh_matches = [kw for kw in work_from_home_scams if kw in content_lower]
        if wfh_matches:
            category_scores['Work From Home Scam'] = len(wfh_matches) * 15
            detected_categories.append('Work From Home Scam')
            base_score -= len(wfh_matches) * 8
            flags.extend(wfh_matches[:5])
        
        mnc_matches = [kw for kw in fake_mnc_patterns if kw in content_lower]
        if mnc_matches:
            category_scores['Fake MNC Impersonation'] = len(mnc_matches) * 20
            detected_categories.append('Fake MNC Impersonation')
            base_score -= len(mnc_matches) * 10
            flags.extend(mnc_matches[:5])
            warnings.append("⚠️ MNC SCAM: Real companies NEVER charge for offer letters or interviews")
        
        internship_matches = [kw for kw in internship_scams if kw in content_lower]
        if internship_matches:
            category_scores['Internship Scam'] = len(internship_matches) * 18
            detected_categories.append('Internship Scam')
            base_score -= len(internship_matches) * 9
            flags.extend(internship_matches[:5])
            warnings.append("🎓 STUDENT SCAM: Legitimate internships NEVER require security fees or training charges")
        
        crypto_matches = [kw for kw in crypto_investment_scams if kw in content_lower]
        if crypto_matches:
            category_scores['Crypto/Investment Scam'] = len(crypto_matches) * 22
            detected_categories.append('Crypto/Investment Scam')
            base_score -= len(crypto_matches) * 12
            flags.extend(crypto_matches[:5])
            warnings.append("💰 INVESTMENT FRAUD: Job offers requiring wallet access or deposits are SCAMS")
        
        task_matches = [kw for kw in task_based_scams if kw in content_lower]
        if task_matches:
            category_scores['Task/Delivery Scam'] = len(task_matches) * 16
            detected_categories.append('Task-Based Scam')
            base_score -= len(task_matches) * 7
            flags.extend(task_matches[:5])
        
        standard_flags = [word for word in suspicious_keywords if word in content_lower]
        if content_type == 'job':
            job_flags = [word for word in job_fraud_keywords if word in content_lower]
            standard_flags.extend(job_flags)
            
            payment_flags = [word for word in payment_scams if word in content_lower]
            if payment_flags:
                standard_flags.extend(payment_flags)
                base_score -= 50
                warnings.append("⛔ PAYMENT SCAM ALERT: Legitimate employers NEVER ask for upfront payments, fees, or deposits!")
                warnings.append("🚨 DO NOT PAY - This is 100% a scam. Report to cybercrime.gov.in")
                detected_categories.append('Payment Scam')
        
        all_flags = standard_flags + flags
        flags = list(set(all_flags))
        flag_count = len(flags)
        
        breakdown['risk'] = min(100, flag_count * 15 + sum(category_scores.values()))
        base_score -= (flag_count * 5)
        
        if len(content_data) < 20:
            breakdown['language'] = 30
            base_score -= 15
            explanation = "⚠️ Text is too short for comprehensive analysis. "
            warnings.append("Insufficient content for deep analysis")
        elif flag_count == 0 and not detected_categories:
            breakdown['language'] = 100
            explanation = "✅ No specific threat keywords detected. Content appears legitimate. "
        else:
            breakdown['language'] = max(20, 100 - (flag_count * 12))
            base_score -= (flag_count * 3)
        
        if detected_categories:
            category_list = ', '.join(detected_categories)
            explanation = f"🚨 SCAM DETECTED: This appears to be a {category_list}. "
            
            if flag_count >= 8:
                explanation += f"Detected {flag_count} critical fraud indicators including: {', '.join(flags[:6])}... "
                explanation += "EXTREME DANGER - This is almost certainly a scam."
                warnings.append("🛑 CRITICAL: Multiple scam categories detected - DO NOT PROCEED")
            elif flag_count >= 5:
                explanation += f"Detected {flag_count} high-risk patterns: {', '.join(flags[:5])}... "
                explanation += "Strong indicators of fraudulent activity."
                warnings.append("DANGER: Multiple fraud indicators - very high probability of scam")
            elif flag_count >= 3:
                explanation += f"Found {flag_count} suspicious patterns: {', '.join(flags[:4])}. "
                explanation += "Proceed with extreme caution."
                warnings.append("WARNING: Suspicious patterns detected - verify independently")
            else:
                explanation += f"Contains concerning elements: {', '.join(flags[:3])}. "
                warnings.append("Caution advised - verify authenticity before proceeding")
                
        elif flag_count > 0:
            explanation = f"⚠️ Detected {flag_count} suspicious pattern(s): {', '.join(flags[:5])}{'...' if len(flags) > 5 else ''}. "
            if flag_count >= 3:
                explanation += "Multiple warning signs present."
                warnings.append("Multiple suspicious patterns found - independent verification required")
            else:
                explanation += "Some concerns detected."
                warnings.append("Verify legitimacy before taking action")

    final_score = max(0, min(100, base_score))
    
    if final_score >= 95:
        verdict = "Safe"
        risk_level = "LOW"
    elif final_score >= 75:
        verdict = "Moderate Safe"
        risk_level = "MODERATE-LOW"
        warnings.append("Proceed with caution - verify information independently")
    elif final_score >= 50:
        verdict = "Moderate Unsafe"
        risk_level = "MODERATE-HIGH"
        warnings.append("⚠️ WARNING: Significant risk indicators present - careful verification required")
    else:
        verdict = "Unsafe"
        risk_level = "CRITICAL"
        warnings.append("🛑 DANGER: Strong indicators of fraud/malicious content - avoid interaction")

    result = {
        "verdict": verdict,
        "score": final_score,
        "risk_level": risk_level,
        "breakdown": breakdown,
        "flags": flags,
        "warnings": warnings,
        "source_type": source_type,
        "explanation": explanation
    }

    if user_email:
        conn = get_db_connection()
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute("SELECT UserID FROM Users WHERE Email = ?", (user_email,))
                row = cursor.fetchone()
                if row:
                    user_id = row['UserID']
                    db_details = f"{explanation} | Flags: {', '.join(flags)}" if flags else explanation
                    cursor.execute("""
                        INSERT INTO Scans (UserID, ContentType, ContentSnippet, Verdict, TrustScore, Details, ScanDate)
                        VALUES (?, ?, ?, ?, ?, ?, ?)
                    """, (user_id, content_type, content_data[:500], result['verdict'], result['score'], db_details, datetime.datetime.now()))
                    conn.commit()
                    print(f"💾 Saved scan for {user_email}")
                conn.close()
            except Exception as e:
                print(f"❌ DB Error: {e}")

    return jsonify(result)

@app.route('/api/history', methods=['POST'])
def get_history():
    data = request.json
    user_email = data.get('email')

    history = []
    conn = get_db_connection()
    if conn and user_email:
        try:
            cursor = conn.cursor()
            query = """
                SELECT s.ContentType, s.ContentSnippet, s.Verdict, s.TrustScore, s.ScanDate 
                FROM Scans s
                JOIN Users u ON s.UserID = u.UserID
                WHERE u.Email = ?
                ORDER BY s.ScanDate DESC
                LIMIT 10
            """
            cursor.execute(query, (user_email,))
            rows = cursor.fetchall()
            for row in rows:
                history.append({
                    "type": row['ContentType'],
                    "snippet": row['ContentSnippet'],
                    "verdict": row['Verdict'],
                    "score": row['TrustScore'],
                    "date": row['ScanDate']
                })
            conn.close()
        except Exception as e:
            print(f"❌ History Error: {e}")
    
    return jsonify(history)

@app.route('/api/forgot-password', methods=['POST'])
def forgot_password():
    data = request.json
    email = data.get('email')

    if not email:
        return jsonify({"error": "Email is required"}), 400

    default_pw = "12345"
    hashed_pw = generate_password_hash(default_pw)

    conn = get_db_connection()
    if conn:
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT UserID FROM Users WHERE Email = ?", (email,))
            if not cursor.fetchone():
                return jsonify({"error": "User not found"}), 404

            cursor.execute("UPDATE Users SET PasswordHash = ? WHERE Email = ?", (hashed_pw, email))
            conn.commit()
            conn.close()
            
            return jsonify({"message": f"Success! Your password has been reset to: {default_pw}"}), 200
        except Exception as e:
            return jsonify({"error": str(e)}), 500
    return jsonify({"error": "DB Connection Failed"}), 500

if __name__ == '__main__':
    init_db()
    app.run(debug=True, port=5000)
