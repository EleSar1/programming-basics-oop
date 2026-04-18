class Category:
    def __init__(self, name: str) -> None:
        self.name = name
        self.ledger = []

    def deposit(self, amount: float, description: str="") -> None:
        self.ledger.append({"amount": amount, "description": description})

    def get_balance(self) -> float:
        balance = 0.0
        for obj in self.ledger:
            balance += obj["amount"]

        return balance

    def check_funds(self, amount: float) -> bool:
        return amount <= self.get_balance()
    
    def withdraw(self, amount: float, description: str=""):
        if self.check_funds(amount):
            self.ledger.append({"amount": -amount, "description": description})
            return True
        return False
    
    def transfer(self, amount: float, category) -> bool:
        if self.withdraw(amount, f"Transfer to {category.name}"):
            category.deposit(amount, f"Transfer from {self.name}")
            return True
        return False
    
    def __str__(self):
        title = self.name.center(30, "*")
        rows = []
        for data in self.ledger:
            rows.append(f"{data['description'][:23]:<23}{data['amount']:>7.2f}")
        
        total = f"Total: {self.get_balance():.2f}"
        return "\n".join([title] + rows + [total])


def create_spend_chart(categories):
    total_spent = 0
    for category in categories:
        for data in category.ledger:
            if data["amount"] < 0:
                total_spent += abs(data["amount"])

    percentages = []
    for category in categories:
        spent = abs(sum(data["amount"] for data in category.ledger if data["amount"] < 0))
        percentages.append((spent / total_spent) * 100)

    rows = []
    rows.append("Percentage spent by category")
    for n in range(100, -1, -10):
        row = f"{n:>3}| "
        for percentage in percentages:
            if percentage >= n:
                row += "o  "
            else:
                row += "   "
        rows.append(row)  

    horizontal = "    " + "-" * (3 * len(categories) + 1)
    rows.append(horizontal)
    max_len = max(len(category.name) for category in categories)
    for i in range(max_len):
        row = "     "
        for category in categories:
            if i < len(category.name):
                row += category.name[i] + "  "
            else:
                row += "   "
        rows.append(row)
    
    return "\n".join(rows)