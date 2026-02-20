#!/usr/bin/env python
"""
Test script for TrustScore API
Run after starting the Django server
"""
import requests
import json

BASE_URL = "http://localhost:8000/api"

def test_api():
    print("=== TrustScore API Test ===\n")
    
    # 1. Register user
    print("1. Registering user...")
    register_data = {
        "username": "testuser",
        "email": "test@example.com",
        "password": "testpass123"
    }
    response = requests.post(f"{BASE_URL}/trustscore/register/", json=register_data)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}\n")
    
    # 2. Login
    print("2. Logging in...")
    login_data = {
        "username": "testuser",
        "password": "testpass123"
    }
    response = requests.post(f"{BASE_URL}/auth/login/", json=login_data)
    tokens = response.json()
    access_token = tokens.get('access')
    print(f"Status: {response.status_code}")
    print(f"Access Token: {access_token[:50]}...\n")
    
    headers = {"Authorization": f"Bearer {access_token}"}
    
    # 3. Submit profile
    print("3. Submitting profile text...")
    profile_data = {
        "profile_text": "I am a dedicated professional with over 10 years of experience in software development. I believe in delivering high-quality work and maintaining strong ethical standards. My colleagues describe me as reliable, honest, and collaborative."
    }
    response = requests.post(f"{BASE_URL}/trustscore/profile/submit/", 
                            json=profile_data, headers=headers)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}\n")
    
    # 4. Calculate trust score
    print("4. Calculating trust score...")
    response = requests.post(f"{BASE_URL}/trustscore/score/calculate/", 
                            headers=headers)
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}\n")
    
    # 5. Get detailed breakdown
    print("5. Getting detailed breakdown...")
    response = requests.get(f"{BASE_URL}/trustscore/score/breakdown/", 
                           headers=headers)
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}\n")
    
    # 6. Get profile
    print("6. Getting current profile...")
    response = requests.get(f"{BASE_URL}/trustscore/profile/", headers=headers)
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}\n")

if __name__ == "__main__":
    try:
        test_api()
    except Exception as e:
        print(f"Error: {e}")
