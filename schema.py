from pydantic import BaseModel, Field
from typing import Dict, Optional, List, Any, Tuple
from datetime import datetime

# Request Models
class BasicQueryRequest(BaseModel):
    user_input: str = Field(..., description="The legal query from the user", min_length=1)
    location: Optional[str] = Field(None, description="User's location for jurisdiction-specific advice")

class AdaptiveQueryRequest(BaseModel):
    user_input: str = Field(..., description="The legal query from the user", min_length=1)
    location: Optional[str] = Field(None, description="User's location for jurisdiction-specific advice")
    feedback: Optional[str] = Field(None, description="Previous feedback to improve learning")

class EnhancedQueryRequest(BaseModel):
    user_input: str = Field(..., description="The legal query from the user", min_length=1)
    location: Optional[str] = Field(None, description="User's location for jurisdiction-specific advice")
    collect_feedback: Optional[bool] = Field(False, description="Whether to collect feedback for this query")

class FeedbackRequest(BaseModel):
    query: str = Field(..., description="The original query", min_length=1)
    domain: str = Field(..., description="The classified domain")
    confidence: float = Field(..., description="The confidence score", ge=0.0, le=1.0)
    feedback: str = Field(..., description="User feedback (helpful/not helpful)", min_length=1)
    session_id: Optional[str] = Field(None, description="Session identifier")

# Response Models
class BasicResponse(BaseModel):
    domain: str
    confidence: float
    legal_route: str
    timeline: str
    outcome: str
    process_steps: str
    glossary: Dict[str, str]
    session_id: str
    timestamp: str

class AdaptiveResponse(BaseModel):
    domain: str
    confidence: float
    legal_route: str
    timeline: str
    outcome: str
    process_steps: str
    glossary: Dict[str, str]
    session_id: str
    timestamp: str
    location_insights: Optional[Dict[str, Any]] = None
    data_driven_advice: Optional[str] = None
    risk_assessment: Optional[str] = None
    learning_applied: bool = False

class EnhancedResponse(BaseModel):
    session_id: str
    timestamp: str
    user_query: str
    domain: str
    confidence: float
    alternative_domains: List[Tuple[str, float]]
    legal_route: str
    timeline_range: Tuple[int, int]
    estimated_cost: Tuple[int, int]
    success_rate: float
    complexity_score: int
    jurisdiction: str
    required_documents: List[str]
    alternative_routes: List[str]
    process_steps: List[Dict[str, Any]]
    detected_jargon: List[str]
    glossary_definitions: Dict[str, str]
    constitutional_backing: Optional[str] = None
    constitutional_articles: Optional[List[Dict]] = None
    crime_data_insights: Optional[Dict[str, Any]] = None
    response_time: float
    confidence_explanation: str

class FeedbackResponse(BaseModel):
    message: str
    feedback_recorded: bool
    session_id: Optional[str] = None
    learning_applied: bool = False
    confidence_adjustment: Optional[float] = None

class HealthResponse(BaseModel):
    status: str
    timestamp: str
    version: str
    components: Dict[str, str]

class StatsResponse(BaseModel):
    total_queries: int
    successful_classifications: int
    average_confidence: float
    average_response_time: float
    feedback_received: int
    top_domains: Dict[str, int]
    system_uptime: str
    enhanced_features_enabled: bool
    ml_classifier_stats: Optional[Dict[str, Any]] = None
    route_engine_stats: Optional[Dict[str, Any]] = None
    feedback_stats: Optional[Dict[str, Any]] = None

class APIInfoResponse(BaseModel):
    title: str
    description: str
    version: str
    available_agents: List[str]
    endpoints: List[Dict[str, str]]
    documentation_url: str

# Legacy compatibility
class LegalQuery(BaseModel):
    user_input: str
    feedback: Optional[str] = None

class LegalResponse(BaseModel):
    domain: str
    confidence: float
    legal_route: str
    timeline: str
    outcome: str
    process_steps: str
    glossary: Dict[str, str]