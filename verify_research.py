import requests
import time
import sys

BASE_URL = "http://localhost:8001"

def verify_api():
    print("1. Checking API Health...")
    try:
        response = requests.get(f"{BASE_URL}/")
        if response.status_code == 200:
            print("   ✅ API is running")
        else:
            print(f"   ❌ API returned {response.status_code}")
            return
    except Exception as e:
        print(f"   ❌ Could not connect to API: {e}")
        return

    print("\n2. Submitting Research Task...")
    query = "Current market trends for autonomous tractors in 2025"
    try:
        response = requests.post(f"{BASE_URL}/research", json={"query": query})
        if response.status_code == 200:
            data = response.json()
            task_id = data["task_id"]
            print(f"   ✅ Task submitted. ID: {task_id}")
        else:
            print(f"   ❌ Failed to submit task: {response.text}")
            return
    except Exception as e:
        print(f"   ❌ Error submitting task: {e}")
        return

    print("\n3. Polling for Results...")
    start_time = time.time()
    while True:
        try:
            response = requests.get(f"{BASE_URL}/tasks/{task_id}")
            if response.status_code == 200:
                task = response.json()
                status = task["status"]
                elapsed = time.time() - start_time
                print(f"   ⏳ Status: {status} (Elapsed: {elapsed:.1f}s)")
                
                if status == "completed":
                    print("\n   ✅ Research Completed!")
                    print("   --- Result Snippet ---")
                    print(task["result"][:500] + "...")
                    break
                elif status == "failed":
                    print(f"\n   ❌ Research Task Failed: {task.get('result')}")
                    break
                
                if elapsed > 60:
                    print("\n   ❌ Timeout waiting for results.")
                    break
                
                time.sleep(2)
            else:
                print(f"   ❌ Error checking status: {response.text}")
                break
        except Exception as e:
            print(f"   ❌ Polling error: {e}")
            break

if __name__ == "__main__":
    verify_api()
