class ShoppingCart:

    def __init__(self):
        self.items = []
        self.coupon_applied = False

    def add(self, name, price, qty=1):
        if qty < 1:
            raise ValueError("Quantity must be at least 1")
        
        self.items.append({
            "name": name,
            "price": price,
            "qty": qty
        })
        
    def subtotal(self):
        total = 0
            
        for item in self.items:
            total += item["price"] * item["qty"]

        return total
    
    def apply_coupon(self, code):
        if code != "SAVE10":
            raise ValueError("Invalid coupon code")
        
        if self.coupon_applied:
            raise ValueError("Coupon already applied")

        self.coupon_applied = True
        
        
    def discounted_subtotal(self):
        if self.coupon_applied:
            return self.subtotal() * 0.90

        return self.subtotal()
    
    def shipping(self):
        if self.discounted_subtotal() >= 500:
            return 0

        return 40
    
    def total(self):
        return round(
            self.discounted_subtotal() + self.shipping(), 2
        )