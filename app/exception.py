

class APIRequestError(Exception):
    """Status code not 200"""
    pass


class JSONError(Exception):
    """Error parsing JSON"""
    pass


class APIKeyError(Exception):
    """Error with API key"""
    pass
