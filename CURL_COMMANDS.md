# Legal Agent API - cURL Test Commands

## Base URL Configuration
```bash
# For local testing
BASE_URL="http://localhost:8000"

# For Render deployment (replace with your actual URL)
BASE_URL="https://your-app-name.onrender.com"
```

## 1. GET / - API Information and Available Agents

```bash
curl -X GET "$BASE_URL/" \
  -H "Accept: application/json"
```

**Expected Response:**
```json
{
  "title": "Legal Agent API",
  "description": "A comprehensive legal assistant system...",
  "version": "2.0.0",
  "available_agents": [...],
  "endpoints": [...],
  "documentation_url": "/docs"
}
```

## 2. GET /health - Health Check Endpoint

```bash
curl -X GET "$BASE_URL/health" \
  -H "Accept: application/json"
```

**Expected Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-01T12:00:00",
  "version": "2.0.0",
  "components": {
    "basic_agent": "healthy",
    "adaptive_agent": "healthy",
    "enhanced_agent": "healthy"
  }
}
```

## 3. POST /basic-query - Basic Legal Agent Queries

### Tenant Rights Query
```bash
curl -X POST "$BASE_URL/basic-query" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json" \
  -d '{
    "user_input": "My landlord is not returning my security deposit",
    "location": "Mumbai"
  }'
```

### Employment Law Query
```bash
curl -X POST "$BASE_URL/basic-query" \
  -H "Content-Type: application/json" \
  -d '{
    "user_input": "My boss is not giving my salary for 3 months",
    "location": "Delhi"
  }'
```

### Consumer Rights Query
```bash
curl -X POST "$BASE_URL/basic-query" \
  -H "Content-Type: application/json" \
  -d '{
    "user_input": "I bought a defective mobile phone and seller refuses refund",
    "location": "Bangalore"
  }'
```

## 4. POST /adaptive-query - Adaptive Agent with Learning Capabilities

### Workplace Harassment Query
```bash
curl -X POST "$BASE_URL/adaptive-query" \
  -H "Content-Type: application/json" \
  -d '{
    "user_input": "I am being sexually harassed at workplace by my supervisor",
    "location": "Chennai",
    "feedback": "helpful"
  }'
```

### Domestic Violence Query
```bash
curl -X POST "$BASE_URL/adaptive-query" \
  -H "Content-Type: application/json" \
  -d '{
    "user_input": "My husband beats me daily and threatens to kill me",
    "location": "Pune",
    "feedback": null
  }'
```

### Property Dispute Query
```bash
curl -X POST "$BASE_URL/adaptive-query" \
  -H "Content-Type: application/json" \
  -d '{
    "user_input": "My neighbor has illegally occupied part of my land",
    "location": "Hyderabad",
    "feedback": "not helpful"
  }'
```

## 5. POST /enhanced-query - Enhanced Agent with Constitutional Backing

### Criminal Law Query
```bash
curl -X POST "$BASE_URL/enhanced-query" \
  -H "Content-Type: application/json" \
  -d '{
    "user_input": "I was raped by my neighbor last night",
    "location": "Kolkata",
    "collect_feedback": true
  }'
```

### Cyber Crime Query
```bash
curl -X POST "$BASE_URL/enhanced-query" \
  -H "Content-Type: application/json" \
  -d '{
    "user_input": "Someone hacked my bank account and transferred money",
    "location": "Mumbai",
    "collect_feedback": false
  }'
```

### Elder Abuse Query
```bash
curl -X POST "$BASE_URL/enhanced-query" \
  -H "Content-Type: application/json" \
  -d '{
    "user_input": "My son is physically abusing me and not giving food",
    "location": "Jaipur",
    "collect_feedback": true
  }'
```

## 6. POST /feedback - Submit Feedback for Responses

### Positive Feedback
```bash
curl -X POST "$BASE_URL/feedback" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "My landlord is not returning my security deposit",
    "domain": "tenant_rights",
    "confidence": 0.85,
    "feedback": "helpful",
    "session_id": "session-123"
  }'
```

### Negative Feedback
```bash
curl -X POST "$BASE_URL/feedback" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "My boss is not giving salary",
    "domain": "employment_law",
    "confidence": 0.65,
    "feedback": "not helpful",
    "session_id": "session-456"
  }'
```

### Detailed Feedback
```bash
curl -X POST "$BASE_URL/feedback" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "Someone robbed my house",
    "domain": "criminal_law",
    "confidence": 0.95,
    "feedback": "very helpful, exactly what I needed",
    "session_id": "session-789"
  }'
```

## 7. GET /stats - Usage Statistics and Metrics

```bash
curl -X GET "$BASE_URL/stats" \
  -H "Accept: application/json"
```

**Expected Response:**
```json
{
  "total_queries": 150,
  "successful_classifications": 142,
  "average_confidence": 0.78,
  "average_response_time": 0.45,
  "feedback_received": 89,
  "top_domains": {
    "criminal_law": 45,
    "tenant_rights": 32,
    "employment_law": 28
  },
  "system_uptime": "2:15:30",
  "enhanced_features_enabled": true
}
```

## Testing Script

To run all tests at once, use the provided script:

```bash
# Make script executable
chmod +x test_endpoints.sh

# Run all tests
./test_endpoints.sh
```

## Error Testing

### Invalid Input
```bash
curl -X POST "$BASE_URL/basic-query" \
  -H "Content-Type: application/json" \
  -d '{
    "user_input": ""
  }'
```

### Invalid Endpoint
```bash
curl -X GET "$BASE_URL/invalid-endpoint" \
  -H "Accept: application/json"
```

### Malformed JSON
```bash
curl -X POST "$BASE_URL/basic-query" \
  -H "Content-Type: application/json" \
  -d '{"user_input": "test"'
```

## API Documentation

- **Swagger UI**: `$BASE_URL/docs`
- **ReDoc**: `$BASE_URL/redoc`
- **OpenAPI JSON**: `$BASE_URL/openapi.json`

## Response Format Examples

All endpoints return JSON responses with appropriate HTTP status codes:
- `200`: Success
- `400`: Bad Request (validation errors)
- `404`: Not Found
- `422`: Unprocessable Entity (validation errors)
- `500`: Internal Server Error
- `503`: Service Unavailable (agent not available)
