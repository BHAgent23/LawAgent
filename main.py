from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
import time
import logging
import sys
import os
from datetime import datetime
from typing import Dict, Optional, Any

# Import schemas
from schema import (
    BasicQueryRequest, AdaptiveQueryRequest, EnhancedQueryRequest, FeedbackRequest,
    BasicResponse, AdaptiveResponse, EnhancedResponse, FeedbackResponse,
    HealthResponse, StatsResponse, APIInfoResponse,
    LegalQuery, LegalResponse  # Legacy compatibility
)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Global variables for agents
basic_agent = None
adaptive_agent = None
enhanced_agent = None
app_start_time = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager"""
    global basic_agent, adaptive_agent, enhanced_agent, app_start_time

    logger.info("Starting Legal Agent API...")
    app_start_time = datetime.now()

    # Initialize agents
    try:
        # Import and initialize basic agent
        from legal_agent import create_legal_agent
        basic_agent = create_legal_agent()
        logger.info("✅ Basic Legal Agent initialized")

        # Import and initialize adaptive agent
        from adaptive_legal_agent import create_adaptive_legal_agent
        adaptive_agent = create_adaptive_legal_agent()
        logger.info("✅ Adaptive Legal Agent initialized")

        # Import and initialize enhanced agent
        from working_enhanced_agent import create_working_enhanced_agent
        enhanced_agent = create_working_enhanced_agent()
        logger.info("✅ Enhanced Legal Agent initialized")

    except Exception as e:
        logger.error(f"Error initializing agents: {e}")
        # Create fallback basic functionality
        basic_agent = None
        adaptive_agent = None
        enhanced_agent = None

    yield

    logger.info("Shutting down Legal Agent API...")

# FastAPI app setup
app = FastAPI(
    title="Legal Agent API",
    description="A comprehensive FastAPI-based legal assistant system with multiple agent types for intelligent legal guidance across 10+ legal domains.",
    version="2.0.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend domains
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

# Utility functions
def generate_session_id() -> str:
    """Generate a unique session ID"""
    import uuid
    return str(uuid.uuid4())

def get_uptime() -> str:
    """Get application uptime"""
    if app_start_time:
        uptime = datetime.now() - app_start_time
        return str(uptime).split('.')[0]  # Remove microseconds
    return "Unknown"

# API Endpoints

@app.get("/", response_model=APIInfoResponse)
async def get_api_info():
    """
    **GET /** - API information and available agents

    Returns comprehensive information about the Legal Agent API including:
    - Available agent types (Basic, Adaptive, Enhanced)
    - All available endpoints
    - API documentation links
    """
    return APIInfoResponse(
        title="Legal Agent API",
        description="A comprehensive legal assistant system with ML-driven classification, dataset-driven routes, and adaptive learning capabilities.",
        version="2.0.0",
        available_agents=[
            "Basic Legal Agent - Core legal guidance functionality",
            "Adaptive Legal Agent - Learning-enabled agent with feedback integration",
            "Enhanced Legal Agent - Advanced ML-driven agent with constitutional backing"
        ],
        endpoints=[
            {"method": "GET", "path": "/", "description": "API information and available agents"},
            {"method": "GET", "path": "/health", "description": "Health check endpoint"},
            {"method": "POST", "path": "/basic-query", "description": "Basic legal agent queries"},
            {"method": "POST", "path": "/adaptive-query", "description": "Adaptive agent with learning capabilities"},
            {"method": "POST", "path": "/enhanced-query", "description": "Enhanced agent with constitutional backing"},
            {"method": "POST", "path": "/feedback", "description": "Submit feedback for responses"},
            {"method": "GET", "path": "/stats", "description": "Usage statistics and metrics"}
        ],
        documentation_url="/docs"
    )

@app.get("/health", response_model=HealthResponse)
async def health_check():
    """
    **GET /health** - Health check endpoint

    Returns the current health status of the API and all its components:
    - Overall system status
    - Individual agent availability
    - System timestamp and version
    """
    components = {}

    # Check agent availability
    if basic_agent is not None:
        components["basic_agent"] = "healthy"
    else:
        components["basic_agent"] = "unavailable"

    if adaptive_agent is not None:
        components["adaptive_agent"] = "healthy"
    else:
        components["adaptive_agent"] = "unavailable"

    if enhanced_agent is not None:
        components["enhanced_agent"] = "healthy"
    else:
        components["enhanced_agent"] = "unavailable"

    # Determine overall status
    healthy_components = sum(1 for status in components.values() if status == "healthy")
    overall_status = "healthy" if healthy_components > 0 else "degraded"

    return HealthResponse(
        status=overall_status,
        timestamp=datetime.now().isoformat(),
        version="2.0.0",
        components=components
    )

@app.post("/basic-query", response_model=BasicResponse)
async def basic_query(request: BasicQueryRequest):
    """
    **POST /basic-query** - Basic legal agent queries

    Process legal queries using the basic legal agent with core functionality:
    - Domain classification
    - Legal route recommendations
    - Process steps explanation
    - Glossary term identification
    """
    try:
        if basic_agent is None:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="Basic legal agent is not available"
            )

        # Create query input (LegalQueryInput doesn't have location parameter)
        from legal_agent import LegalQueryInput
        query_input = LegalQueryInput(
            user_input=request.user_input,
            feedback=None
        )

        # Process query
        response = basic_agent.process_query(query_input)

        # Convert process_steps list to string for BasicResponse
        def format_process_steps_as_string(steps):
            if isinstance(steps, list):
                # Join steps with newlines (steps already have numbering)
                return "\n".join(steps)
            elif isinstance(steps, str):
                return steps
            else:
                return "Process steps not available"

        return BasicResponse(
            domain=response.domain,
            confidence=response.confidence,
            legal_route=response.legal_route,
            timeline=response.timeline,
            outcome=response.outcome,
            process_steps=format_process_steps_as_string(response.process_steps),
            glossary=response.glossary,
            session_id=response.session_id,
            timestamp=response.timestamp
        )

    except Exception as e:
        logger.error(f"Error in basic query: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing basic query: {str(e)}"
        )

@app.post("/adaptive-query", response_model=AdaptiveResponse)
async def adaptive_query(request: AdaptiveQueryRequest):
    """
    **POST /adaptive-query** - Adaptive agent with learning capabilities

    Process legal queries using the adaptive legal agent with learning features:
    - ML-driven domain classification with learning
    - Feedback integration for improved accuracy
    - Location-based insights
    - Risk assessment capabilities
    """
    try:
        if adaptive_agent is None:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="Adaptive legal agent is not available"
            )

        # Create query input (adaptive agent uses LegalQueryInput from legal_agent)
        from legal_agent import LegalQueryInput
        query_input = LegalQueryInput(
            user_input=request.user_input,
            feedback=request.feedback
        )

        # Process query with learning
        response = adaptive_agent.process_query_with_learning(query_input)

        # Convert process_steps list to string for AdaptiveResponse
        def format_process_steps_as_string(steps):
            if isinstance(steps, list):
                # Join steps with newlines (steps already have numbering)
                return "\n".join(steps)
            elif isinstance(steps, str):
                return steps
            else:
                return "Process steps not available"

        return AdaptiveResponse(
            domain=response.domain,
            confidence=response.confidence,
            legal_route=response.legal_route,
            timeline=response.timeline,
            outcome=response.outcome,
            process_steps=format_process_steps_as_string(response.process_steps),
            glossary=response.glossary,
            session_id=response.session_id,
            timestamp=response.timestamp,
            location_insights=getattr(response, 'location_insights', None),
            data_driven_advice=getattr(response, 'data_driven_advice', None),
            risk_assessment=getattr(response, 'risk_assessment', None),
            learning_applied=bool(request.feedback)
        )

    except Exception as e:
        logger.error(f"Error in adaptive query: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing adaptive query: {str(e)}"
        )

@app.post("/enhanced-query", response_model=EnhancedResponse)
async def enhanced_query(request: EnhancedQueryRequest):
    """
    **POST /enhanced-query** - Enhanced agent with constitutional backing

    Process legal queries using the enhanced legal agent with advanced features:
    - ML-driven classification with TF-IDF + Naive Bayes + Cosine Similarity
    - Dataset-driven legal routes from 1,122+ case patterns
    - Constitutional backing with Indian Constitutional articles
    - Dynamic glossary with jargon detection
    - Crime data insights and risk assessment
    """
    try:
        if enhanced_agent is None:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="Enhanced legal agent is not available"
            )

        # Process enhanced query (working_enhanced_agent uses process_query method)
        response = enhanced_agent.process_query(request.user_input)

        # Helper function to parse timeline range
        def parse_timeline_range(timeline_str):
            try:
                if isinstance(timeline_str, str) and '-' in timeline_str:
                    # Extract numbers from "85-224 days" format
                    parts = timeline_str.replace(' days', '').split('-')
                    if len(parts) == 2:
                        return (int(parts[0]), int(parts[1]))
                return (30, 180)  # Default range
            except:
                return (30, 180)

        # Helper function to parse cost range
        def parse_cost_range(cost_str):
            if isinstance(cost_str, str) and cost_str.lower() == "varies":
                return (5000, 50000)  # Default cost range in INR
            return (5000, 50000)

        # Helper function to format process steps
        def format_process_steps(steps):
            if isinstance(steps, list):
                formatted_steps = []
                for i, step in enumerate(steps):
                    if isinstance(step, str):
                        formatted_steps.append({
                            "step_number": i + 1,
                            "description": step,
                            "category": "legal_process"
                        })
                    elif isinstance(step, dict):
                        formatted_steps.append(step)
                return formatted_steps
            return []

        # Convert SimpleEnhancedResponse to EnhancedResponse format
        return EnhancedResponse(
            session_id=response.session_id,
            timestamp=response.timestamp,
            user_query=response.user_query,
            domain=response.domain,
            confidence=response.confidence,
            alternative_domains=getattr(response, 'alternative_domains', []),
            legal_route=response.legal_route,
            timeline_range=parse_timeline_range(response.timeline),
            estimated_cost=parse_cost_range(getattr(response, 'estimated_cost', "Varies")),
            success_rate=getattr(response, 'success_rate', 0.7),
            complexity_score=int(getattr(response, 'complexity_score', 1)),  # Convert to int
            jurisdiction=getattr(response, 'jurisdiction', "India"),
            required_documents=getattr(response, 'required_documents', []),
            alternative_routes=getattr(response, 'alternative_routes', []),
            process_steps=format_process_steps(response.process_steps or []),
            detected_jargon=getattr(response, 'detected_jargon', []),
            glossary_definitions=getattr(response, 'glossary_definitions', {}),
            constitutional_backing=response.constitutional_backing,
            constitutional_articles=getattr(response, 'constitutional_articles', []),
            crime_data_insights=getattr(response, 'crime_data_insights', {}),
            response_time=response.response_time,
            confidence_explanation=getattr(response, 'confidence_explanation', "ML-based classification")
        )

    except Exception as e:
        logger.error(f"Error in enhanced query: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing enhanced query: {str(e)}"
        )

@app.post("/feedback", response_model=FeedbackResponse)
async def submit_feedback(request: FeedbackRequest):
    """
    **POST /feedback** - Submit feedback for responses

    Submit user feedback to improve the legal agent's performance:
    - Records feedback for specific queries and domains
    - Applies learning to improve future classifications
    - Adjusts confidence scores based on feedback
    - Supports session-based feedback tracking
    """
    try:
        feedback_recorded = False
        learning_applied = False
        confidence_adjustment = None

        # Try to submit feedback to available agents
        if enhanced_agent is not None:
            try:
                enhanced_agent.process_feedback(
                    query=request.query,
                    domain=request.domain,
                    confidence=request.confidence,
                    feedback=request.feedback
                )
                feedback_recorded = True
                learning_applied = True

                # Calculate confidence adjustment (simplified)
                if "helpful" in request.feedback.lower():
                    confidence_adjustment = 0.3
                elif "not helpful" in request.feedback.lower():
                    confidence_adjustment = -0.2

            except Exception as e:
                logger.error(f"Error submitting feedback to enhanced agent: {e}")

        elif adaptive_agent is not None:
            try:
                adaptive_agent.process_feedback_learning(
                    query=request.query,
                    domain=request.domain,
                    feedback=request.feedback,
                    confidence=request.confidence
                )
                feedback_recorded = True
                learning_applied = True

            except Exception as e:
                logger.error(f"Error submitting feedback to adaptive agent: {e}")

        elif basic_agent is not None:
            try:
                basic_agent.feedback_system.collect_feedback(
                    query=request.query,
                    domain=request.domain,
                    feedback=request.feedback,
                    session_id=request.session_id or generate_session_id()
                )
                feedback_recorded = True

            except Exception as e:
                logger.error(f"Error submitting feedback to basic agent: {e}")

        if not feedback_recorded:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="No agents available to process feedback"
            )

        return FeedbackResponse(
            message="Feedback submitted successfully",
            feedback_recorded=feedback_recorded,
            session_id=request.session_id,
            learning_applied=learning_applied,
            confidence_adjustment=confidence_adjustment
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error submitting feedback: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error submitting feedback: {str(e)}"
        )

@app.get("/stats", response_model=StatsResponse)
async def get_stats():
    """
    **GET /stats** - Usage statistics and metrics

    Returns comprehensive usage statistics and performance metrics:
    - Total queries processed across all agents
    - Classification accuracy and confidence metrics
    - Response time performance
    - Feedback statistics and learning metrics
    - System uptime and component health
    """
    try:
        # Initialize default stats
        stats = {
            "total_queries": 0,
            "successful_classifications": 0,
            "average_confidence": 0.0,
            "average_response_time": 0.0,
            "feedback_received": 0,
            "top_domains": {},
            "system_uptime": get_uptime(),
            "enhanced_features_enabled": False,
            "ml_classifier_stats": None,
            "route_engine_stats": None,
            "feedback_stats": None
        }

        # Get stats from available agents
        if enhanced_agent is not None:
            try:
                enhanced_stats = enhanced_agent.get_system_status()
                stats.update({
                    "total_queries": enhanced_stats.get("queries_processed", 0),
                    "successful_classifications": enhanced_stats.get("queries_processed", 0),
                    "average_confidence": 0.8,  # Default value since not tracked in working agent
                    "average_response_time": 0.5,  # Default value
                    "feedback_received": len(getattr(enhanced_agent, 'feedback_data', {})),
                    "enhanced_features_enabled": enhanced_stats.get("ml_classification", False),
                    "ml_classifier_stats": {"available": enhanced_stats.get("ml_classification", False)},
                    "route_engine_stats": {"available": enhanced_stats.get("dataset_routes", False)},
                    "feedback_stats": {"total_feedback": len(getattr(enhanced_agent, 'feedback_data', {}))}
                })
            except Exception as e:
                logger.error(f"Error getting enhanced agent stats: {e}")

        elif adaptive_agent is not None:
            try:
                adaptive_stats = adaptive_agent.get_performance_summary()
                stats.update({
                    "total_queries": adaptive_stats.get("total_queries", 0),
                    "successful_classifications": adaptive_stats.get("successful_classifications", 0),
                    "average_confidence": adaptive_stats.get("average_confidence", 0.0),
                    "feedback_received": adaptive_stats.get("feedback_received", 0)
                })
            except Exception as e:
                logger.error(f"Error getting adaptive agent stats: {e}")

        elif basic_agent is not None:
            try:
                feedback_stats = basic_agent.get_feedback_stats()
                stats.update({
                    "feedback_received": feedback_stats.get("total_feedback", 0),
                    "top_domains": feedback_stats.get("domains", {})
                })
            except Exception as e:
                logger.error(f"Error getting basic agent stats: {e}")

        return StatsResponse(**stats)

    except Exception as e:
        logger.error(f"Error getting stats: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error retrieving statistics: {str(e)}"
        )

# Legacy endpoint for backward compatibility
@app.post("/legal-query", response_model=LegalResponse)
async def process_legal_query_legacy(query: LegalQuery):
    """
    Legacy endpoint for backward compatibility.
    Redirects to basic-query functionality.
    """
    try:
        # Convert to new format
        request = BasicQueryRequest(
            user_input=query.user_input,
            location=None
        )

        # Process using basic query
        response = await basic_query(request)

        # Convert back to legacy format
        return LegalResponse(
            domain=response.domain,
            confidence=response.confidence,
            legal_route=response.legal_route,
            timeline=response.timeline,
            outcome=response.outcome,
            process_steps=response.process_steps,
            glossary=response.glossary
        )

    except Exception as e:
        logger.error(f"Error in legacy endpoint: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing legacy query: {str(e)}"
        )

# Error handlers
@app.exception_handler(404)
async def not_found_handler(request, exc):
    return JSONResponse(
        status_code=404,
        content={
            "detail": "Endpoint not found",
            "available_endpoints": [
                "GET /",
                "GET /health",
                "POST /basic-query",
                "POST /adaptive-query",
                "POST /enhanced-query",
                "POST /feedback",
                "GET /stats"
            ]
        }
    )

@app.exception_handler(500)
async def internal_error_handler(request, exc):
    return JSONResponse(
        status_code=500,
        content={
            "detail": "Internal server error",
            "message": "Please check the server logs for more information"
        }
    )

if __name__ == "__main__":
    import uvicorn
    import os
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)