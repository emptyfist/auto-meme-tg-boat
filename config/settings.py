from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Access the API_TOKEN from environment variables
API_TOKEN = os.getenv("API_TOKEN")
SERVER_IP = os.getenv("SERVER_IP")
SERVER_PORT = os.getenv("SERVER_PORT")

if not API_TOKEN:
    raise ValueError("No API_TOKEN found in environment variables. Please check your .env file.")

if not SERVER_IP:
    raise ValueError("No SERVER_IP found in environment variables. Please check your .env file.")

if not SERVER_PORT:
    raise ValueError("No SERVER_PORT found in environment variables. Please check your .env file.")