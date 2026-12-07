import requests
import json
import sys

def send_cheer(player_id, cheer_category):
    """
    Sends a specific cheer category to a friend.
    """
    url = "https://live.meowii.app/api/PlayerCheer/v1/create"
    
    headers = {
        "User-Agent": "BestHTTP",
        "Content-Type": "application/x-www-form-urlencoded",
        "Authorization": "Bearer YOUR_BEARER_TOKEN_HERE"    #bearer token here
    }
    
    payload = {
        "PlayerIdTo": str(player_id),
        "CheerCategory": str(cheer_category)
    }
    
    print(f"\nSending Cheer Category {cheer_category} to player {player_id}...")
    
    try:
        response = requests.post(url, headers=headers, data=payload)
        
        if response.status_code == 200:
            data = response.json()
            if data.get("Success"):
                print("✅ Success! Cheer sent.")
                msg_data = json.loads(data.get("Message", "{}"))
                print(f"🎉 Remaining Cheer Credits: {msg_data.get('CheerCredit')}")
            else:
                print("❌ API returned failure:", data)
        elif response.status_code == 401:
            print("❌ 401 Unauthorized. Your Bearer token has expired. You need to capture a new one from your app!")
        else:
            print(f"❌ Request failed with status code: {response.status_code}")
            print("Response:", response.text)
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Network error occurred: {e}")

if __name__ == "__main__":
    print("--- 🐾 Meowii Cheer Sender 🐾 ---")
    
    target_id = input("Enter your friend's Player ID (e.g., 640580128): ").strip()
    
    print("\nAvailable Cheer Categories (Estimated):")
    print("0: General")
    print("1: Helpful")
    print("2: Great Host")
    print("3: Sportsman")
    print("4: Creative")
    
    category = input("Enter Cheer Category Number (0-4): ").strip()
    
    if not target_id.isdigit() or not category.isdigit():
        print("Error: Player ID and Category must be numbers.")
        sys.exit(1)
        
    send_cheer(player_id=target_id, cheer_category=int(category))