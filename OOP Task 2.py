class Appliance:
    """
    Parent class representing a general household appliance.
    """
    # --- FIX: Changed _init_ to __init__ ---
    def __init__(self, brand, model):
        # Common attributes for all appliances
        self.brand = brand
        self.model = model
        self.is_on = False

    def get_status(self):
        """Returns the current operational status."""
        status = "ON" if self.is_on else "OFF"
        return f"{self.brand} {self.model} is currently {status}."

    def turn_on(self):
        """
        Base method for turning the appliance on.
        This method will be overridden in child classes.
        """
        if not self.is_on:
            self.is_on = True
            print(f"🔌 {self.brand} {self.model} is now powered on.")
        else:
            print(f"⚠️ {self.brand} {self.model} is already running.")

# --- Example Usage to verify the fix ---
# appliance1 = Appliance("Samsung", "Fridge-X")
# print(appliance1.get_status())
# appliance1.turn_on()
# print(appliance1.get_status())