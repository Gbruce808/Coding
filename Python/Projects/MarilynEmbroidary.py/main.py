class Badge:
    def __init__(self, badge_id=None, badge_size=None, badge_colour=None):
        self.badge_id = badge_id
        self.badge_size = badge_size
        self.badge_colour = badge_colour
        

def get_order_details():
    badge_id = input("Enter the badge ID: ")
    if badge_id == "":
        print("Badge ID cannot be empty.")
        return None

    badge_size = input("Enter the badge size (small, medium, large): ")
    if badge_size not in ["small", "medium", "large"]:
        print("Invalid badge size. Please enter small, medium, or large.")
        return None

    badge_colour = input("Enter the badge colour: ")
    if badge_colour == "":
        print("Badge colour cannot be empty.")
        return None

    cust_name = input("Enter customer name: ")
    if badge_colour == "":
        print("Name cannot be empty.")
        return None

    return badge_id, badge_size, badge_colour, cust_name

details = get_order_details()
if details:
    order = Badge(*details)
    print(f"Order created: ID={order.badge_id}, Size={order.badge_size}, Colour={order.badge_colour}")
else:
    print("Order not created due to invalid input.")