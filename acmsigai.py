import tkinter as tk
from tkinter import messagebox

class Member:
    def __init__(self, name):
        self.name = name
        self.balance = 0.0

class Expense:
    def __init__(self, payer, amount, shared_with):
        self.payer = payer
        self.amount = amount
        self.shared_with = shared_with

class SmartSplit:
    def __init__(self):
        self.members = {}
        self.expenses = []

    def add_member(self, name):
        if name not in self.members:
            self.members[name] = Member(name)

    def add_expense(self, payer, amount, shared_with):
        if payer not in self.members:
            messagebox.showerror("Error", f"Payer '{payer}' not found!")
            return

        if len(shared_with) == 0:
            messagebox.showerror("Error", "No people to share the expense!")
            return

        self.expenses.append(Expense(payer, amount, shared_with))
        split_amount = amount / len(shared_with)

        for person in shared_with:
            if person not in self.members:
                messagebox.showwarning("Warning", f"Member '{person}' not found!")
                continue

            if person == payer:
                self.members[payer].balance += amount - split_amount
            else:
                self.members[person].balance -= split_amount

    def get_balances(self):
        result = "Final Balances:\n"
        for name, member in self.members.items():
            sign = "+" if member.balance >= 0 else "-"
            result += f"{name:<10}: {sign}₹{abs(member.balance):.2f}\n"
        return result

# GUI App
class SmartSplitApp:
    def __init__(self, root):
        self.app = SmartSplit()
        self.root = root
        self.root.title("SmartSplit")

        # Add member frame
        self.member_entry = tk.Entry(root, width=20)
        self.member_entry.grid(row=0, column=0, padx=5, pady=5)
        tk.Button(root, text="Add Member", command=self.add_member).grid(row=0, column=1)

        # Expense frame
        self.payer_entry = tk.Entry(root, width=15)
        self.payer_entry.grid(row=1, column=0, padx=5)
        self.amount_entry = tk.Entry(root, width=10)
        self.amount_entry.grid(row=1, column=1)
        self.shared_entry = tk.Entry(root, width=25)
        self.shared_entry.grid(row=1, column=2)
        tk.Button(root, text="Add Expense", command=self.add_expense).grid(row=1, column=3)

        # Labels
        tk.Label(root, text="Payer").grid(row=2, column=0)
        tk.Label(root, text="Amount").grid(row=2, column=1)
        tk.Label(root, text="Shared with (comma-separated)").grid(row=2, column=2)

        # Result frame
        tk.Button(root, text="Show Balances", command=self.show_balances).grid(row=3, column=0, columnspan=2, pady=10)
        self.result_text = tk.Text(root, height=10, width=50)
        self.result_text.grid(row=4, column=0, columnspan=4, padx=10)

    def add_member(self):
        name = self.member_entry.get().strip()
        if name:
            self.app.add_member(name)
            messagebox.showinfo("Success", f"Added member: {name}")
            self.member_entry.delete(0, tk.END)

    def add_expense(self):
        payer = self.payer_entry.get().strip()
        try:
            amount = float(self.amount_entry.get().strip())
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid amount.")
            return

        shared_with = [name.strip() for name in self.shared_entry.get().split(",") if name.strip()]
        self.app.add_expense(payer, amount, shared_with)

        self.payer_entry.delete(0, tk.END)
        self.amount_entry.delete(0, tk.END)
        self.shared_entry.delete(0, tk.END)

    def show_balances(self):
        self.result_text.delete(1.0, tk.END)
        result = self.app.get_balances()
        self.result_text.insert(tk.END, result)

# Run the GUI
if __name__ == "__main__":
    root = tk.Tk()
    app = SmartSplitApp(root)
    root.mainloop()
