"""
Interloquial Experiment - Database Connection

This module provides connection to the Supabase database for analysis.
"""

import os
from dotenv import load_dotenv
from supabase import create_client, Client

# Load environment variables
load_dotenv()

# Configuration
SUPABASE_URL = os.getenv('SUPABASE_URL')
SUPABASE_KEY = os.getenv('SUPABASE_SERVICE_KEY')  # Use service key for full access

def get_client() -> Client:
    """Get a Supabase client instance."""
    if not SUPABASE_URL or not SUPABASE_KEY:
        raise ValueError(
            "Missing Supabase credentials. "
            "Set SUPABASE_URL and SUPABASE_SERVICE_KEY in .env file"
        )
    return create_client(SUPABASE_URL, SUPABASE_KEY)


def get_participants(completed_only: bool = True) -> list:
    """Fetch all participants from the database."""
    client = get_client()
    query = client.table('participants').select('*')

    if completed_only:
        query = query.not_.is_('completed_at', 'null')

    response = query.execute()
    return response.data


def get_responses() -> list:
    """Fetch all responses from the database."""
    client = get_client()
    response = client.table('responses').select('*').execute()
    return response.data


def get_outputs() -> list:
    """Fetch all outputs with their metrics."""
    client = get_client()
    response = client.table('outputs').select('*').execute()
    return response.data


def get_style_scores() -> list:
    """Fetch aggregated style scores from the view."""
    client = get_client()
    response = client.table('style_scores').select('*').execute()
    return response.data


def get_style_comparison() -> list:
    """Fetch overall style comparison from the view."""
    client = get_client()
    response = client.table('style_comparison').select('*').execute()
    return response.data


if __name__ == '__main__':
    # Test connection
    try:
        client = get_client()
        print("Connected to Supabase successfully!")

        participants = get_participants()
        print(f"Found {len(participants)} completed participants")

        responses = get_responses()
        print(f"Found {len(responses)} responses")
    except Exception as e:
        print(f"Connection error: {e}")
