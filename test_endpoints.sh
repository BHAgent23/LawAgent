#!/bin/bash

# Legal Agent API - Comprehensive cURL Test Commands
# ===================================================

# Set the base URL (change this to your deployed URL)
BASE_URL="http://localhost:8000"
# For Render deployment, use: BASE_URL="https://your-app-name.onrender.com"

echo "🧪 Testing Legal Agent API Endpoints"
echo "======================================"
echo "Base URL: $BASE_URL"
echo ""

# 1. GET / - API Information
echo "1️⃣  Testing GET / - API Information"
echo "-----------------------------------"
curl -X GET "$BASE_URL/" \
  -H "Accept: application/json" \
  | jq '.'
echo -e "\n"

# 2. GET /health - Health Check
echo "2️⃣  Testing GET /health - Health Check"
echo "--------------------------------------"
curl -X GET "$BASE_URL/health" \
  -H "Accept: application/json" \
  | jq '.'
echo -e "\n"

# 3. POST /basic-query - Basic Legal Query
echo "3️⃣  Testing POST /basic-query - Basic Legal Query"
echo "--------------------------------------------------"
curl -X POST "$BASE_URL/basic-query" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json" \
  -d '{
    "user_input": "My landlord is not returning my security deposit",
    "location": "Mumbai"
  }' \
  | jq '.'
echo -e "\n"

# 4. POST /adaptive-query - Adaptive Query with Learning
echo "4️⃣  Testing POST /adaptive-query - Adaptive Query"
echo "--------------------------------------------------"
curl -X POST "$BASE_URL/adaptive-query" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json" \
  -d '{
    "user_input": "I was sexually harassed at workplace by my boss",
    "location": "Delhi",
    "feedback": "helpful"
  }' \
  | jq '.'
echo -e "\n"

# 5. POST /enhanced-query - Enhanced Query with Constitutional Backing
echo "5️⃣  Testing POST /enhanced-query - Enhanced Query"
echo "-------------------------------------------------"
curl -X POST "$BASE_URL/enhanced-query" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json" \
  -d '{
    "user_input": "Someone robbed my house and stole jewelry worth 2 lakhs",
    "location": "Bangalore",
    "collect_feedback": true
  }' \
  | jq '.'
echo -e "\n"

# 6. POST /feedback - Submit Feedback
echo "6️⃣  Testing POST /feedback - Submit Feedback"
echo "--------------------------------------------"
curl -X POST "$BASE_URL/feedback" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json" \
  -d '{
    "query": "My landlord is not returning my security deposit",
    "domain": "tenant_rights",
    "confidence": 0.85,
    "feedback": "helpful",
    "session_id": "test-session-123"
  }' \
  | jq '.'
echo -e "\n"

# 7. GET /stats - Usage Statistics
echo "7️⃣  Testing GET /stats - Usage Statistics"
echo "-----------------------------------------"
curl -X GET "$BASE_URL/stats" \
  -H "Accept: application/json" \
  | jq '.'
echo -e "\n"

# Additional Test Cases
echo "🔄 Additional Test Cases"
echo "========================"

# Test with criminal law query
echo "🚨 Criminal Law Query:"
curl -X POST "$BASE_URL/enhanced-query" \
  -H "Content-Type: application/json" \
  -d '{
    "user_input": "I was raped by my neighbor last night",
    "location": "Chennai"
  }' \
  | jq '.domain, .confidence, .legal_route'
echo -e "\n"

# Test with family law query
echo "👨‍👩‍👧‍👦 Family Law Query:"
curl -X POST "$BASE_URL/adaptive-query" \
  -H "Content-Type: application/json" \
  -d '{
    "user_input": "My husband beats me daily and I want divorce",
    "location": "Pune"
  }' \
  | jq '.domain, .confidence, .legal_route'
echo -e "\n"

# Test with cyber crime query
echo "💻 Cyber Crime Query:"
curl -X POST "$BASE_URL/basic-query" \
  -H "Content-Type: application/json" \
  -d '{
    "user_input": "Someone hacked my social media account and is posting inappropriate content",
    "location": "Hyderabad"
  }' \
  | jq '.domain, .confidence, .legal_route'
echo -e "\n"

# Test error handling with empty query
echo "❌ Error Handling Test (Empty Query):"
curl -X POST "$BASE_URL/basic-query" \
  -H "Content-Type: application/json" \
  -d '{
    "user_input": ""
  }' \
  | jq '.'
echo -e "\n"

echo "✅ All endpoint tests completed!"
echo "================================"
echo ""
echo "📊 To view API documentation, visit: $BASE_URL/docs"
echo "📋 To view alternative docs, visit: $BASE_URL/redoc"
