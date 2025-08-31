import jwt
import os
from typing import Dict, Any

JWT_SECRET = os.getenv("JWT_SECRET", "devsecret")
ALGORITHMS = ["HS256"]  # Later: RS256 with JWKS

def jwt_verify(token: str) -> Dict[str, Any]:
    """Verify JWT and return claims. Raises InvalidTokenError on failure."""
    return jwt.decode(token, JWT_SECRET, algorithms=ALGORITHMS)
