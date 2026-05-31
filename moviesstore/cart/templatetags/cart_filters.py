from django import template

register = template.Library()

@register.filter(name='get_quantity')
def get_quantity(cart, movie_id):
    """
    Custom template filter to get the quantity of a specific movie in the cart.
    
    Args:
        cart (dict): The shopping cart, where keys are movie IDs and values are quantities.
        movie_id (int): The ID of the movie for which to retrieve the quantity.
    
    Returns:
        int: The quantity of the specified movie in the cart, or 0 if not found.
    """
    return cart[str(movie_id)]