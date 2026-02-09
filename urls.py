class Url:
    MAIN_URL = 'https://stellarburgers.education-services.ru/api'
    CREATE_USER = f"{MAIN_URL}/auth/register"
    LOGIN_USER = f"{MAIN_URL}/auth/login"
    LOGOUT_USER = f"{MAIN_URL}/auth/logout"
    CREATE_ORDER = f"{MAIN_URL}/orders"
    INGREDIENTS = f"{MAIN_URL}/ingredients"
    GET_USER_INFO = f"{MAIN_URL}/auth/user"