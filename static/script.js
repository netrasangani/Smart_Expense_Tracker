// Load everything when page opens
window.onload = function () {
    loadExpenses();
    loadBudget();
    loadReport();
};

// ---------------------- LOAD EXPENSES ----------------------

async function loadExpenses() {

    const response = await fetch("/expenses");
    const expenses = await response.json();

    let html = "";

    expenses.forEach(expense => {

        html += `
        <div class="expense">

            <div>

                <h3>${expense.category}</h3>

                <p>₹${expense.amount}</p>

                <p>${expense.description}</p>

                <small>${expense.date}</small>

            </div>

            <button onclick="deleteExpense(${expense.expense_id})">
                Delete
            </button>

        </div>
        `;

    });

    document.getElementById("expenseList").innerHTML = html;

}

// ---------------------- ADD EXPENSE ----------------------

async function addExpense() {

    const amount = document.getElementById("amount").value;
    const category = document.getElementById("category").value;
    const description = document.getElementById("description").value;

    if (amount === "" || category === "" || description === "") {
        alert("Please fill all fields.");
        return;
    }

    await fetch("/expenses", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({

            amount: Number(amount),
            category: category,
            description: description

        })

    });

    document.getElementById("amount").value = "";
    document.getElementById("category").value = "";
    document.getElementById("description").value = "";

    loadExpenses();
    loadBudget();
    loadReport();

}

// ---------------------- DELETE ----------------------

async function deleteExpense(id) {

    await fetch(`/expenses/${id}`, {

        method: "DELETE"

    });

    loadExpenses();
    loadBudget();
    loadReport();

}

// ---------------------- BUDGET ----------------------

async function loadBudget() {

    const response = await fetch("/budget");

    const budget = await response.json();

    document.getElementById("budget").innerHTML = budget.budget;
    document.getElementById("spent").innerHTML = budget.spent;
    document.getElementById("remaining").innerHTML = budget.remaining;

}

// ---------------------- REPORT ----------------------

async function loadReport() {

    const response = await fetch("/reports");

    const report = await response.json();

    document.getElementById("total").innerHTML = report.total;

    document.getElementById("highest").innerHTML =
        JSON.stringify(report.highest_expense, null, 4);

}