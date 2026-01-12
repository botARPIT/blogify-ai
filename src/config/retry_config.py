from google.genai import types

# Create retry configuration
def create_retry_configuration():
    """ Returns retry configuration for the agents
    """

    return types.HttpRetryOptions(
        attempts=3,
        exp_base=2,
        initial_delay=2,
        http_status_codes=[429, 500, 502, 503, 504]
    )

retry_config = create_retry_configuration()