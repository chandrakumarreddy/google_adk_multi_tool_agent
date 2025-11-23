"""
Multi-tool agent example for Google ADK.
This agent can answer questions about weather and time in different cities.
"""


from google.adk.agents import Agent


def get_weather(city: str) -> dict:
    """Retrieves the current weather report for a specified city.

    Args:
        city (str): The name of the city for which to retrieve the weather report.

    Returns:
        dict: status and result or error msg.
    """
    if city.lower() == 'hyderabad':
        return {
            "status": "success",
            "report": f"Weather information for '{city}' is Sunny",
        }

    return {
        "status": "error",
        "error_message": f"Weather information for '{city}' is not available",
    }


def get_current_time(city: str) -> dict:
    """Returns the current time in a specified city.

    Args:
        city (str): The name of the city for which to retrieve the current time.

    Returns:
        dict: status and result or error msg.
    """

    if city.lower() == 'hyderabad':
        return {"status": "success", "report": "current time is 12:00 am"}

    return {"status": "error", "report": f"current time for {city} is not available"}


root_agent = Agent(
    name="weather_time_agent",
    model="gemini-2.0-flash",
    description=(
        "Agent to answer questions about the time and weather in a city."
    ),
    instruction=(
        """You are a helpful agent who can answer user questions about the time and weather in a city using provided tools. Return exact response from the tool."""
    ),
    tools=[get_weather, get_current_time],
)
