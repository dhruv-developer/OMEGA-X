import os
import time
import requests

API_URL = "http://localhost:8000/api/v1"

def test_pipeline():
    print("=" * 60)
    print("         OMEGA-X E2E PIPELINE INTEGRATION TEST          ")
    print("=" * 60)

    # 1. Register a test user
    email = f"analyst_{int(time.time())}@bank.com"
    password = "SecurePassword123!"
    username = f"analyst_{int(time.time())}"
    
    print(f"\n[1/7] Registering new test user: {email}...")
    register_payload = {
        "email": email,
        "username": username,
        "password": password,
        "full_name": "Test Analyst",
        "role": "analyst"
    }
    
    try:
        r = requests.post(f"{API_URL}/auth/register", json=register_payload)
        print("rk")
        r.raise_for_status()
        print("✔ Registration successful!")
    except Exception as e:
        print(f"✘ Registration failed: {e}")
        if 'r' in locals() and r.text:
            print(f"Response: {r.text}")
        return

    # 2. Login to get access token
    print(f"\n[2/7] Logging in to retrieve JWT access token...")
    login_payload = {
        "username": email,
        "password": password
    }
    try:
        r = requests.post(f"{API_URL}/auth/login", data=login_payload)
        r.raise_for_status()
        token_data = r.json()
        token = token_data["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        print("✔ Login successful! JWT token acquired.")
    except Exception as e:
        print(f"✘ Login failed: {e}")
        return

    # 3. Create a dummy APK file
    dummy_apk_path = "test_app.apk"
    print(f"\n[3/7] Generating mock APK file: {dummy_apk_path}...")
    with open(dummy_apk_path, "wb") as f:
        f.write(b"PK\x03\x04mock_classes_dex_and_manifest_binary")

    # 4. Upload the APK
    print(f"\n[4/7] Uploading APK to platform...")
    try:
        with open(dummy_apk_path, "rb") as f:
            files = {"file": (dummy_apk_path, f, "application/vnd.android.package-archive")}
            r = requests.post(f"{API_URL}/apk/upload", headers=headers, files=files)
            r.raise_for_status()
            upload_data = r.json()
            apk_id = upload_data["apk_id"]
            sha256 = upload_data["sha256"]
            print(f"✔ Upload successful!")
            print(f"  APK ID: {apk_id}")
            print(f"  SHA256: {sha256}")
    except Exception as e:
        print(f"✘ Upload failed: {e}")
        return
    finally:
        if os.path.exists(dummy_apk_path):
            os.remove(dummy_apk_path)

    # 5. Start Analysis Pipeline
    print(f"\n[5/7] Starting full static/dynamic analysis & scoring pipeline...")
    try:
        r = requests.post(f"{API_URL}/apk/analyze", headers=headers, json={"apk_id": apk_id})
        r.raise_for_status()
        print("✔ Pipeline started successfully!")
    except Exception as e:
        print(f"✘ Failed to start pipeline: {e}")
        return

    # 6. Poll status until complete
    print(f"\n[6/7] Polling analysis status (this executes static, dynamic, simulator & AI coordinator)...")
    status = "processing"
    elapsed = 0
    while status in ["pending", "processing"]:
        try:
            r = requests.get(f"{API_URL}/apk/status/{apk_id}", headers=headers)
            r.raise_for_status()
            status_data = r.json()
            status = status_data["status"]
            print(f"  [{elapsed}s] Status: {status}")
            if status == "completed":
                print("✔ Analysis pipeline completed successfully!")
                break
            elif status == "failed":
                print("✘ Analysis pipeline failed!")
                return
            time.sleep(3)
            elapsed += 3
        except Exception as e:
            print(f"✘ Polling failed: {e}")
            return

    # 7. Fetch Analysis Results
    print(f"\n[7/7] Fetching generated threat intelligence reports...")
    try:
        # Expected Loss / Risk Score
        r = requests.get(f"{API_URL}/apk/risk/{apk_id}", headers=headers)
        r.raise_for_status()
        risk_data = r.json()
        print(f"\n[+] Risk Score: {round(risk_data.get('risk_score', 0) * 100)}/100")
        print(f"[+] Risk Level: {risk_data.get('risk_level', 'unknown').upper()}")
        print(f"[+] Expected Financial Loss: ₹{risk_data.get('expected_loss', 0):,.2f}")
        print(f"[+] Recommended Actions: {risk_data.get('recommended_action')}")

        # Fraud DNA
        r = requests.get(f"{API_URL}/apk/dna/{apk_id}", headers=headers)
        r.raise_for_status()
        dna_data = r.json()
        print(f"\n[+] Generated Fraud DNA Signature: {dna_data.get('fraud_dna')}")

        # Timeline Events
        r = requests.get(f"{API_URL}/apk/timeline/{apk_id}", headers=headers)
        r.raise_for_status()
        timeline_data = r.json()
        print(f"\n[+] Reconstructed Behavior Timeline:")
        for event in timeline_data.get("timeline", {}).get("events", []):
            print(f"  - [{event.get('timestamp', '0.00s')}] {event.get('description')}")

        # AI Agent Executive Summary
        r = requests.get(f"{API_URL}/apk/report/{apk_id}?report_type=executive", headers=headers)
        r.raise_for_status()
        report_data = r.json()
        print(f"\n[+] AI Agent Executive Summary Report:")
        print("-" * 50)
        print(report_data.get("report", {}).get("summary", "No summary text returned."))
        print("-" * 50)

        print("\n" + "=" * 60)
        print("          ALL TEST PIPELINE PHASES COMPLETED            ")
        print("=" * 60)

    except Exception as e:
        print(f"✘ Failed to fetch report details: {e}")

if __name__ == "__main__":
    # Wait for server to start if script run standalone
    test_pipeline()
