import requests
from typing import Dict, Optional

from config.settings import *

class TokenFetcher:
    """
    A class for fetching token information from the backend API.
    
    Attributes:
        base_url (str): The base URL of the backend API
    """
    
    def __init__(self, base_url: str):
        """
        Initialize the TokenFetcher with the base URL.
        
        Args:
            base_url (str): The base URL of the backend API
        """
        self.base_url = base_url.rstrip('/')
        
    async def get_token_info(self, token_address: str) -> Optional[Dict]:
        """
        Fetch token information from the backend API.
        
        Args:
            token_address (str): The token address to fetch information for
            
        Returns:
            Optional[Dict]: Token information including name, symbol, etc. or None if request fails
        """
        try:
            params = {
                'address': token_address,
                'network': 'sol'  # Static network parameter
            }
            response = requests.get(
                f"{self.base_url}/tokens/detail",
                params=params,
                timeout=10
            )
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f"Error fetching token info: {e}")
            return None

# Create a singleton instance
token_fetcher = TokenFetcher(f"http://{SERVER_IP}:{SERVER_PORT}")  # Updated with the correct backend URL
