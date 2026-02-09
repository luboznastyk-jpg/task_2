class Msg:

    USER_ALREADY_EXIST = 'User already exists'
    CREATE_USER_NO_DATA =  'Email, password and name are required fields'
    LOGIN_USER_INCORRECT_DATA =  'email or password are incorrect'
    CREATE_ORDER_INVALID_INGREDIENTS = 'Ingredient ids must be provided'
    UNAUTHORIZED_USER =  'You should be authorised'

class Ingredients:
    ingredients =  {"ingredients": ["61c0c5a71d1f82001bdaaa6d", "61c0c5a71d1f82001bdaaa6f", "61c0c5a71d1f82001bdaaa72"]}

class Burger:
    burger_name = 'Флюоресцентный spicy бессмертный бургер'